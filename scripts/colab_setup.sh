#!/bin/bash
set -e

export HF_TOKEN="$(cat /content/.hf_token)"

echo "=== 1. Repo ==="
if [ ! -d /content/NESS-Net/.git ]; then
  git clone -b reproduction https://github.com/j1s4nn/NESS-Net.git /content/NESS-Net
else
  cd /content/NESS-Net && git pull origin reproduction
fi

echo "=== 2. Data from Hugging Face ==="
mkdir -p /content/data
python -m pip install -q "huggingface_hub>=0.27"
hf download j1s4nn/ness-net-data train_data.zip --repo-type dataset --local-dir /content/data
hf download j1s4nn/ness-net-data test_data.zip --repo-type dataset --local-dir /content/data
cd /content/NESS-Net
unzip -oq /content/data/train_data.zip -d /content/NESS-Net
unzip -oq /content/data/test_data.zip -d /content/NESS-Net
mkdir -p /content/NESS-Net/logs /content/NESS-Net/checkpoints/a100 /content/NESS-Net/results
# keep token for checkpoint sync

echo "=== 3. Swin-B ImageNet checkpoint ==="
if [ ! -s /content/NESS-Net/swin_base_patch4_window12_384_22k.pth ]; then
  wget -q -O /content/NESS-Net/swin_base_patch4_window12_384_22k.pth \
    https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_base_patch4_window12_384_22k.pth
fi

echo "=== 4. Verify base environment ==="
python -c "
import torch, timm, cv2, scipy, numpy
print('torch', torch.__version__, 'cuda', torch.version.cuda)
print('gpu', torch.cuda.get_device_name(0), 'count', torch.cuda.device_count())
print('timm', timm.__version__, 'numpy', numpy.__version__, 'scipy', scipy.__version__)
"
python - <<'PY'
import os
root='/content/NESS-Net/dataset/train_data'
for d in ['img','depth','gt','mask','gray','rgb-lab','depth-lab','gt_refinement']:
    p=os.path.join(root,d)
    print(d, len(os.listdir(p)))
PY
echo "SETUP_DONE"
