#!/bin/bash
# gen1 driver for glc-f-repo-act: batches of shards; 4 workers 06-22Z, 12 at night; waits while load >= 40
cd /data/lint/glc-work/glc-f-repo-act || exit 2
G=/data/lint/ast-store/glc-f-repo-act/gen1
C=$(git rev-parse --short HEAD)
a=${1:-0}   # first shard (another host may build the lower range)
while [ $a -le 710 ]; do
  l=$(cut -d" " -f1 /proc/loadavg | cut -d. -f1)
  if [ "$l" -ge 40 ]; then echo "$(date -u +%H:%M:%SZ) load $l wait"; sleep 120; continue; fi
  h=$(date -u +%H); h=$((10#$h))
  if [ $h -ge 6 ] && [ $h -lt 22 ]; then w=4; else w=12; fi
  b=$((a + 3*w - 1)); [ $b -gt 710 ] && b=710
  echo "$(date -u +%H:%M:%SZ) load $l shards $a-$b workers $w"
  timeout 7200 nice -n 10 /data/lint/venv/bin/python -m compiler.frontends.repoact.run build --scope $G --shards $a-$b --workers $w --run gen1-$C 2>&1 | tail -2
  rc=(${PIPESTATUS[@]})              # build rc, tail rc
  echo "$(date -u +%H:%M:%SZ) shards $a-$b rc ${rc[0]} tail ${rc[1]}"
  if [ "${rc[0]}" -ne 0 ]; then echo "$(date -u +%H:%M:%SZ) build rc ${rc[0]}: stop (re-run skips finished shards)"; exit "${rc[0]}"; fi
  a=$((b + 1))
done
echo "$(date -u +%H:%M:%SZ) driver done"
