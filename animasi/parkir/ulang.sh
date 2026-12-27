#!/bin/bash
# ulang A0 dan A2 (topi) sesudah render utama
cd "$(dirname "$0")"; O=$1; while pgrep -f "bash ./render.sh" >/dev/null; do sleep 2; done
mkdir -p $O/lama; mv $O/A0_00*.png $O/lama/; for i in $(seq 11 37); do mv $O/A2_$(printf %04d $i).png $O/lama/; done
exec ./render.sh $O A0 A2
