#!/bin/bash
# Sekali di awal tiap sesi baru:  bash pasang.sh   (aman diulang)
set -e
R="$(cd "$(dirname "$0")" && pwd)"
S=""; [ "$(id -u)" = 0 ] || S=sudo
sambung(){ # semua kode memakai alamat /home/user/animasi dan /home/user/makehumancommunity
  [ "$(readlink -f "/home/user/$1")" = "$R/$1" ] && return
  [ -e "/home/user/$1" ] && { echo "/home/user/$1 sudah ada dan bukan dari repo ini, periksa dulu"; exit 1; }
  $S mkdir -p /home/user; $S ln -s "$R/$1" "/home/user/$1"; }
sambung animasi; sambung makehumancommunity
butuh=(); for p in ffmpeg fluidsynth fluid-soundfont-gm fonts-noto-color-emoji libgl1 libegl1 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libice6; do dpkg -s $p >/dev/null 2>&1 || butuh+=($p); done
[ ${#butuh[@]} = 0 ] || { $S apt-get update -qq; $S apt-get install -y -qq "${butuh[@]}"; }
if ! python3 -c 'import sys;sys.exit(sys.version_info[:2]!=(3,13))'; then   # bpy 5.3.1 butuh Python 3.13
  command -v uv >/dev/null || python3 -m pip install -q --break-system-packages uv
  uv venv -q --seed --python 3.13 /home/user/.venv-animasi; $S ln -sf /home/user/.venv-animasi/bin/python3 /usr/local/bin/python3; hash -r
fi
python3 -m pip install -q --root-user-action=ignore bpy==5.3.1 numpy==2.5.3 scipy==1.18.1 opencv-python-headless==5.1.0.95 pillow skia-python==144.1 soundfile==0.14.0 mido==1.3.3 scikit-image onnxruntime sherpa-onnx==2.0.4
W="$R/animasi/alat/asr/m"; mkdir -p "$W"
[ -f "$W/sherpa-onnx-whisper-small/small-tokens.txt" ] || curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C "$W"
python3 -c 'import bpy,skia,cv2,scipy,soundfile,mido,onnxruntime,sherpa_onnx;print("SIAP: Blender",bpy.app.version_string)'
