import os, shutil, subprocess
from huggingface_hub import hf_hub_download

TOKEN = open("/content/.hf_token").read().strip()
REPO = "/content/NESS-Net"
CK = os.path.join(REPO, "checkpoints/a100")

models = [
    ("NESS_general_35.pth", "j1s4nn/ness-net-ours", "general_35.pth", "--general_stage", "ours_general"),
    ("NESS_refinement_30.pth", "j1s4nn/ness-net-ours", "refinement_30.pth", "", "ours_refinement"),
    ("prof_refinement.pth", "j1s4nn/ness-net-checkpoints", "prof_refinement.pth", "", "prof_refinement"),
]

for name, repo, remote, flag, tag in models:
    dst = os.path.join(CK, name)
    if not os.path.exists(dst):
        hf_hub_download(repo_id=repo, filename=remote, repo_type="model",
                        local_dir="/content/hfckpt", token=TOKEN)
        shutil.copy(os.path.join("/content/hfckpt", remote), dst)
        print("DOWNLOADED", name, flush=True)
    out = os.path.join(REPO, "results", tag)
    if os.path.isdir(out):
        print("EXISTS", tag, flush=True)
        continue
    cmd = (f"python -u test.py --model_path {dst} {flag} "
           f"--data_dir ./dataset --save_dir ./results/{tag}")
    print("RUN", cmd, flush=True)
    subprocess.run(cmd, shell=True, cwd=REPO, check=True)
    print("DONE", tag, flush=True)
print("TEST_FIGS_DONE", flush=True)
