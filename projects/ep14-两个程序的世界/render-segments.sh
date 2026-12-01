#!/usr/bin/env bash
# 分段渲染 ep14（细粒度版）。
#
# 为什么细：整片一次渲染连挂 5 次，失败点随机；机器在电池上跑，单帧耗时
# 从 0.37s 涨到 2–5s，于是「一段太长」本身就是失败原因——单次尝试暴露的时间
# 越久，撞上随机超时的概率越大。所以按 ≤24s 切，挂了只重跑这一小段。
#
# s00 已由第一轮（render-segments.sh 的 f01）产出，这里改名为 s00 并跳过。
set -uo pipefail
cd "$(dirname "$0")"

OUT=renders/seg
mkdir -p "$OUT"
HF="$HOME/.agents/skills/hyperframes/scripts/plugin-cli.mjs"

# 段边界（秒）：必须落在 index.html 的帧边界上，或在帧内任意处（--start/--end 是绝对秒）
b=(0.000 27.356 51.000 74.826 100.000 109.938 135.000 154.655 180.000 201.536 231.086 254.297 288.490)

# 旧文件名迁到新编号
[ -s "$OUT/f01.mp4" ] && [ ! -s "$OUT/s00.mp4" ] && mv "$OUT/f01.mp4" "$OUT/s00.mp4"

n=${#b[@]}
total=$((n-1))

for ((i=0; i<total; i++)); do
  tag=$(printf "s%02d" "$i")
  dst="$OUT/$tag.mp4"
  s=${b[$i]}
  e=${b[$((i+1))]}

  if [ -s "$dst" ]; then
    echo "· $tag 已存在（$s → $e），跳过"
    continue
  fi

  ok=0
  for try in 1 2 3 4; do
    echo "=== $tag（$s → $e s）第 $try 次 ==="
    rm -f "$dst"
    node "$HF" render --quality high --workers 4 \
      --start "$s" --end "$e" --output "$dst" 2>&1 | tail -3
    if [ -s "$dst" ]; then ok=1; break; fi
    echo "  $tag 第 $try 次失败，8 秒后重试"
    sleep 8
  done

  if [ "$ok" -ne 1 ]; then
    echo "✗ $tag 四次都失败；已完成的段保留，修复后重跑本脚本会自动跳过它们"
    exit 1
  fi
  echo "✓ $tag 完成"
done

echo "=== 拼接 $total 段 ==="
: > "$OUT/list.txt"
for ((i=0; i<total; i++)); do
  printf "file 's%02d.mp4'\n" "$i" >> "$OUT/list.txt"
done
ffmpeg -y -f concat -safe 0 -i "$OUT/list.txt" -c copy renders/ep14.mp4 2>&1 | tail -3

echo "=== 成片 ==="
ffprobe -v error -show_entries format=duration,size -of default=nw=1 renders/ep14.mp4