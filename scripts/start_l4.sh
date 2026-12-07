#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
cd /mnt/c/Users/jisan/OneDrive/Desktop/Extra/ness_net
colab stop --all 2>&1 | grep -vi keyring || true
colab new -s ness-l4 --gpu L4 2>&1 | grep -vi keyring
colab status -s ness-l4 2>&1 | grep -vi keyring
