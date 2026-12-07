#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
S=ness-l4
B=/mnt/c/Users/jisan/OneDrive/Desktop/Extra/ness_net
colab upload -s $S "$B/tools/colab_setup.sh" /content/colab_setup.sh 2>&1 | grep -vi keyring
colab upload -s $S "$B/tools/chunk_general.py" /content/chunk_general.py 2>&1 | grep -vi keyring
colab upload -s $S "$B/tools/chunk_refinement.py" /content/chunk_refinement.py 2>&1 | grep -vi keyring
colab upload -s $S /mnt/c/Users/jisan/AppData/Local/Temp/kilo/hf_token.txt /content/.hf_token 2>&1 | grep -vi keyring
colab ls -s $S /content 2>&1 | grep -vi keyring | tail -20
