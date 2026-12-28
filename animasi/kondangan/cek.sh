#!/bin/bash
# ./cek.sh nama kolom "SHOT f,f" ... : beberapa adegan sekaligus, 4 proses
U=$1 T=$2x1 W=${W:-250} PC=${PC:-24} SPP=2 ./uji.sh "${@:3}"
