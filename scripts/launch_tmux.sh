#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
B=/mnt/c/Users/jisan/OneDrive/Desktop/Extra/ness_net
mkdir -p "$B/logs"
tmux kill-session -t ness 2>/dev/null || true
tmux new-session -d -s ness "colab exec -s ness-l4 -f $B/tools/run_all.py --timeout 0 2>&1 | tee -a $B/logs/exec_l4.log"
sleep 2
tmux ls
