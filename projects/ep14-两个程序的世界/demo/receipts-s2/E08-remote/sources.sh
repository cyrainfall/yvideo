#!/usr/bin/env bash
# 本集每一条「复核方式」的合集：把 FACTS.md 里引用的行、以及所有上屏数字重算一遍。
#
# 用法：
#   bash sources.sh                # 默认核对 ~/repo/deepseek-harness
#   DSH=/path/to/repo bash sources.sh
#   bash sources.sh census         # 只跑计数段（几秒）
#   bash sources.sh lines          # 只跑引文段
#
# 输出重定向到 sources.txt，供 G11 的 `采集:` 回链查数字。
set -uo pipefail

DSH="${DSH:-$HOME/repo/deepseek-harness}"
MODE="${1:-all}"
cd "$DSH" || { echo "找不到 DSH 仓库：$DSH" >&2; exit 1; }

HEAD="$(git rev-parse --short=10 HEAD)"
echo "# sources — DSH 仓库 $DSH"
echo "# HEAD $HEAD   taken $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo

# ── 计数段：屏上每个数字的来源 ──────────────────────────────
census() {
  echo "## census · 所有上屏数字的算法"
  echo

  echo "### C1 · 两个 program 各有多少文件"
  echo '$ ./node_modules/.bin/tsc -p tsconfig.host.json --listFilesOnly | wc -l'
  ./node_modules/.bin/tsc -p tsconfig.host.json --listFilesOnly 2>/dev/null | wc -l
  echo '$ ./node_modules/.bin/tsc -p tsconfig.client.json --listFilesOnly | wc -l'
  ./node_modules/.bin/tsc -p tsconfig.client.json --listFilesOnly 2>/dev/null | wc -l
  echo

  echo "### C2 · 源码里的 @Remote 装饰器行（只数有 src 的包，排除 typert 自身）"
  python3 - <<'PY'
import re, pathlib
n, pkgs, stream = 0, set(), 0
for p in pathlib.Path('packages').rglob('*.ts'):
    s = str(p)
    if '/src/' not in s or '/typert/' in s:
        continue
    text = p.read_text(errors='ignore')
    c = len(re.findall(r'^\s+@Remote(?:\(|\s*$)', text, re.M))
    if c:
        n += c
        pkgs.add('/'.join(p.parts[1:3]))
    # 流的写法有两种：`{ mode: 'stream' }` 和 `{ name: 'watch', mode: 'stream' }`
    for m in re.finditer(r'^\s+@Remote\((.*)\)\s*$', text, re.M):
        if re.search(r"mode:\s*'stream'", m.group(1)):
            stream += 1
print(f'decorators={n} packages={len(pkgs)} stream_decorators={stream}')
PY
  echo

  echo "### C3 · 生成物里的端点（只数仍有 src 的包）"
  python3 - <<'PY'
import re, pathlib
tot = stream = pkgs = 0
stale = []
for p in sorted(pathlib.Path('packages').rglob('lib/typert.remote-client.d.ts')):
    owner = p.parent.parent
    if not (owner / 'src').is_dir():
        stale.append(str(owner))
        continue
    m = re.search(r'interface TypertRemoteMap \{(.*?)\n  \}', p.read_text(errors='ignore'), re.S)
    if not m:
        continue
    entries = re.findall(r"^\s+'([^']+)':\s*(.*)$", m.group(1), re.M)
    pkgs += 1
    tot += len(entries)
    stream += sum(1 for _, sig in entries if 'RemoteStreamHandle' in sig)
print(f'endpoints={tot} packages={pkgs} stream={stream} unary={tot - stream}')
print(f'stale_packages={len(stale)}')
orphan = 0
for s in stale:
    d = pathlib.Path(s) / 'lib/typert.remote-client.d.ts'
    m = re.search(r'interface TypertRemoteMap \{(.*?)\n  \}', d.read_text(errors='ignore'), re.S)
    n = len(re.findall(r"^\s+'([^']+)':\s*(.*)$", m.group(1), re.M)) if m else 0
    orphan += n
    print(f'  stale: {s}  endpoints={n}')
print(f'orphan_endpoints={orphan}')
print(f'all_endpoints={tot + orphan}')
PY
  echo

  echo "### C4 · @RemoteScope 在 src 里有几处"
  echo '# src 里真正的装饰器（排除测试与注释）：'
  grep -rn "@RemoteScope" --include=*.ts packages/*/*/src/ 2>/dev/null | grep -v '/tests/' | grep -v '^\s*\*' | wc -l
  echo '# 全仓库（含测试与 fixture）共：'
  grep -rn "@RemoteScope" --include=*.ts packages/ 2>/dev/null | wc -l
  echo '# 那一条 src 命中是什么：'
  grep -rn "@RemoteScope" --include=*.ts packages/*/*/src/ 2>/dev/null
  echo

  echo "### C5 · 错误码：总数、域数、每域分布"
  python3 - <<'PY'
import re, pathlib, collections
codes = set()
for p in pathlib.Path('packages').rglob('*.ts'):
    s = str(p)
    if '/tests/' in s or '/lib/' in s:
        continue
    text = p.read_text(errors='ignore')
    for m in re.finditer(r'interface RemoteErrorDetailsMap \{(.*?)\n  \}', text, re.S):
        for c in re.findall(r"'([a-z][a-z0-9-]*/[a-z0-9-]+)'\s*:", m.group(1)):
            codes.add(c)
dom = collections.Counter(c.split('/')[0] for c in codes)
print(f'codes={len(codes)} domains={len(dom)}')
print('per_domain=' + ' '.join(f'{k}:{v}' for k, v in sorted(dom.items())))
print(f'gateway_codes={dom["gateway"]}')
PY
  echo

  echo "### C6 · TypertLookupMap 一共几个键"
  echo '$ grep -rn "interface TypertLookupMap" --include=*.ts packages/*/*/src/'
  grep -rn "interface TypertLookupMap" --include=*.ts packages/*/*/src/
  echo '# 逐个列出 merge 进去的键：'
  python3 - <<'PY'
import re, pathlib
keys = []
for p in pathlib.Path('packages').rglob('*.ts'):
    s = str(p)
    if '/src/' not in s or '/tests/' in s:
        continue
    text = p.read_text(errors='ignore')
    for m in re.finditer(r'interface TypertLookupMap \{(.*?)\n  \}', text, re.S):
        for k in re.findall(r'^\s+([A-Za-z_][\w]*)\s*:\s*TypertLookup<', m.group(1), re.M):
            keys.append((k, str(p)))
for k, f in keys:
    print(f'  key {k}  <- {f}')
print(f'keys={len(keys)}')
PY
  echo

  echo "### C7 · 生成器禁令的测试跑一遍"
  echo '$ ./node_modules/.bin/vitest run packages/typert/generator/tests/remote-model.spec.ts -t rejects'
  ./node_modules/.bin/vitest run packages/typert/generator/tests/remote-model.spec.ts -t "rejects" 2>&1 \
    | grep -E "Tests +[0-9]+ (passed|failed)|Test Files"
  echo
}

# ── 引文段：FACTS.md 表里的每一行原文 ──────────────────────
lines() {
  echo "## lines · 表 A–H 引用的原文"
  echo
  echo "### 表 A · 两个程序"
  echo '--- tsconfig.json:5-8'
  sed -n '5,8p' tsconfig.json
  echo '--- tsconfig.host.json:2-4'
  sed -n '2,4p' tsconfig.host.json
  echo '--- scripts/typert-faces.ts:5'
  sed -n '5p' scripts/typert-faces.ts
  echo '--- analyzer.ts:374-384（逐 face 建 program，按 face 选 aggregate）'
  sed -n '374,384p' packages/typert/generator/src/analyzer.ts
  echo

  echo "### 表 B · @Remote"
  echo '--- packages/typert/protocol/src/index.ts:278-296'
  sed -n '278,296p' packages/typert/protocol/src/index.ts
  echo '--- 端点写法 examples（session-controller 生成物 47 行）'
  sed -n '47p' packages/api/session-controller/lib/typert.remote-client.d.ts
  echo

  echo "### 表 C · 六条禁令"
  for spec in "1144p:泛型" "1157p:标识符绑定" "1159p:rest" "1160p:默认值" "1163,1172p:signal" "1198p:lookup"; do
    rng="${spec%%:*}"; label="${spec##*:}"
    echo "--- analyzer.ts:${rng#p}（${label}）"
    sed -n "${rng}" packages/typert/generator/src/analyzer.ts
  done
  echo

  echo "### 表 D · wire identity"
  echo '--- file-references.ts:34-37（Host 签名收 Agent）'
  sed -n '34,37p' packages/api/session-controller/src/file-references.ts
  echo '--- typert.remote-client.d.ts:47（Client 签名收 agentId）'
  sed -n '47p' packages/api/session-controller/lib/typert.remote-client.d.ts
  echo '--- typert.remote-client.d.ts:86（描述符只有两个字段）'
  sed -n '86p' packages/api/session-controller/lib/typert.remote-client.d.ts
  echo '--- protocol/src/types.ts:38-41（默认空的 lookup 表）'
  sed -n '38,41p' packages/typert/protocol/src/types.ts
  echo '--- core/agent/src/types.ts:28-36（键 agent）'
  sed -n '28,36p' packages/core/agent/src/types.ts
  echo '--- core/session/src/index.ts:97-101（键 session）'
  sed -n '97,101p' packages/core/session/src/index.ts
  echo '--- api/workspace-files/src/index.ts:92-97（键 workspaceFileScope）'
  sed -n '92,97p' packages/api/workspace-files/src/index.ts
  echo '--- api/workspace-files/src/index.ts:242-249（一个 lookup 登记什么）'
  sed -n '242,249p' packages/api/workspace-files/src/index.ts
  echo '--- api/workspace-files/lib/typert.remote-client.d.ts:15（wire 名变成 Client 形参名）'
  sed -n '15p' packages/api/workspace-files/lib/typert.remote-client.d.ts
  echo

  echo "### 表 E · 一个失败类 + 一张码表"
  echo '--- remote-error.ts:14-16'
  sed -n '14,16p' packages/typert/protocol/src/remote-error.ts
  echo '--- protocol/src/types.ts:103-110（三个载体码）'
  sed -n '103,110p' packages/typert/protocol/src/types.ts
  echo '--- remote-error-codes.ts:11-38（21 个网关基础设施码）'
  sed -n '11,38p' packages/api/gateway/src/remote-error-codes.ts
  echo '--- gateway/src/index.ts:1493-1506（唯一的折叠点）'
  sed -n '1493,1506p' packages/api/gateway/src/index.ts
  echo '--- session-controller/src/agent.ts:104-114（业务码 session/agent-busy）'
  sed -n '104,114p' packages/api/session-controller/src/agent.ts
  echo

  echo "### 表 G · 流走另一个通道"
  echo '--- stream-protocol.ts:6-13'
  sed -n '6,13p' packages/api/gateway/src/stream-protocol.ts
  echo '--- client/index.ts:459（一元走 HTTP RPC）'
  sed -n '459p' packages/api/gateway/src/client/index.ts
  echo '--- client/index.ts:39-49（Journal / Snapshot 流是另一套协议）'
  sed -n '39,49p' packages/api/gateway/src/client/index.ts
  echo '--- docs/api-gateway.md:164（边界句）'
  sed -n '164p' docs/api-gateway.md
  echo

  echo "### 表 H · 构建顺序"
  echo '--- docs/api-gateway.md:102'
  sed -n '102p' docs/api-gateway.md
  echo '--- docs/api-gateway.md:108-116（四个生成物）'
  sed -n '108,116p' docs/api-gateway.md
  echo '--- docs/api-gateway.md:154-160（改约定才要重建；干净工作区不能跳过 Host 段）'
  sed -n '154,160p' docs/api-gateway.md
  echo '--- docs/api-gateway.md:166（层序）'
  sed -n '166p' docs/api-gateway.md
  echo
}

# ── 报错原文段：屏幕上那六句「生成器真的会打出来的话」 ──────
# 这六句是字符串字面量，仓库里那一行以 `this.fail(...)` 开头，
# 所以 G11 的「屏上文字必须是某行开头」对不上源码。这里把它们逐句抠出来落成文件，
# 屏上那六行就挂 `采集:` 回链——数字与原文都从这份输出里查。
rules() {
  echo "## rules · 生成器拒绝不合规签名的原文（逐句从 analyzer.ts 抠出，不是手抄）"
  echo
  python3 - "$@" <<'PY'
import pathlib
want = [
    'generic Remote methods are not supported',
    'Remote parameters must use identifier bindings',
    'Remote parameters cannot be rest parameters',
    'Remote parameters cannot have default values',
    'Remote cancellation must use a parameter named signal with the global AbortSignal type',
    'requires a TypertLookupMap entry',
]
src = pathlib.Path('packages/typert/generator/src/analyzer.ts').read_text().splitlines()
for msg in want:
    for i, line in enumerate(src, 1):
        if msg in line:
            print('analyzer.ts:' + str(i))
            # 最后一条是模板字面量：`non-JSON class parameter ${hostSymbol.name} requires …`
            # 屏幕上演的是 Agent 那个具体形态，这里把插值位置照实标出来。
            print('non-JSON class parameter Agent ' + msg if msg.startswith('requires') else msg)
            print()
            break
    else:
        raise SystemExit('analyzer.ts 里找不到：' + msg)
PY
}

case "$MODE" in
  census) census ;;
  lines) lines ;;
  rules) rules ;;
  all) census; lines; rules ;;
  *) echo "用法：bash sources.sh [all|census|lines|rules]" >&2; exit 2 ;;
esac
