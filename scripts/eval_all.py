import os, re, shutil, subprocess
from huggingface_hub import hf_hub_download, upload_file, HfApi

TOKEN = open("/content/.hf_token").read().strip()
OURS = "j1s4nn/ness-net-ours"
OLD = "j1s4nn/ness-net-checkpoints"
REPO = "/content/NESS-Net"
CK = os.path.join(REPO, "checkpoints/a100")
api = HfApi(token=TOKEN)
env = os.environ.copy()
env["CUDA_VISIBLE_DEVICES"] = "0"

PAT = re.compile(r"\[cost:([0-9.]+)s\]\[\s*(\S+)\s+Dataset\]\s*\[\s*(\S+)\s+Method\]\s*"
                 r"([0-9.]+) mae,\s*([0-9.]+) max-fmeasure,\s*([0-9.]+) mean-fmeasure,\s*([0-9.]+) adp-fmeasure,\s*"
                 r"([0-9.]+) max-Emeasure,\s*([0-9.]+) mean-Emeasure,\s*([0-9.]+) adp-Emeasure,\s*"
                 r"([0-9.]+) S-measure_alpha05,\s*([0-9.]+) Fbw-measure")


def remote_files():
    try:
        return set(api.list_repo_files(OURS, repo_type="model"))
    except Exception as e:
        print("REMOTE_LIST_FAIL", e, flush=True)
        return set()


def up(local, remote):
    if not os.path.exists(local):
        print("MISSING", local, flush=True)
        return
    upload_file(path_or_fileobj=local, path_in_repo=remote,
                repo_id=OURS, repo_type="model", token=TOKEN)
    print("UPLOAD_OK", remote, flush=True)


def run(cmd, cwd):
    print("RUN", cmd, flush=True)
    p = subprocess.Popen(cmd, shell=True, cwd=cwd, env=env,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, bufsize=1)
    for line in p.stdout:
        print(line, end="", flush=True)
    rc = p.wait()
    if rc != 0:
        raise RuntimeError(f"rc={rc}: {cmd}")


p = os.path.join(REPO, "eval/evaluator.py")
s = open(p, encoding="utf-8").read().replace(
    "scipy.ndimage.morphology.distance_transform_edt",
    "scipy.ndimage.distance_transform_edt")
open(p, "w", encoding="utf-8").write(s)

for n in ["prof_general.pth", "prof_refinement.pth"]:
    dst = os.path.join(CK, n)
    if not os.path.exists(dst):
        hf_hub_download(repo_id=OLD, filename=n, repo_type="model",
                        local_dir="/content/hfckpt", token=TOKEN)
        shutil.copy(os.path.join("/content/hfckpt", n), dst)
        print("DOWNLOADED", n, flush=True)


def evaluate(model, general, tag):
    if not os.path.isfile(model):
        print("SKIP", tag, model, flush=True)
        return
    flag = "--general_stage" if general else ""
    run(f"python -u test.py --model_path {model} {flag} --data_dir ./dataset "
        f"--save_dir ./results/{tag} 2>&1 | tee logs/test_{tag}.log", REPO)
    run("python -u main.py --methods NESS-Net --datasets NJU2K_Test NLPR_Test LFSD DES SSD SIP STERE DUTLF-Depth ReDWeb-S "
        f"--pred_root_dir ../results/{tag} --gt_root_dir ../dataset/test_data/gt "
        f"2>&1 | tee ../logs/eval_{tag}.log", os.path.join(REPO, "eval"))
    log = os.path.join(REPO, "logs", f"eval_{tag}.log")
    rows = []
    for line in open(log, encoding="utf-8", errors="replace"):
        m = PAT.search(line)
        if m:
            g = m.groups()
            rows.append((g[1], g[3], g[6], g[9], g[10]))
    csv = os.path.join(REPO, "results", f"metrics_{tag}.csv")
    os.makedirs(os.path.dirname(csv), exist_ok=True)
    with open(csv, "w") as f:
        f.write("dataset,MAE,adpF,adpE,S\n")
        for r in rows:
            f.write(",".join(map(str, r)) + "\n")
    print("ROWS", tag, len(rows), flush=True)
    up(csv, f"metrics_{tag}.csv")
    up(os.path.join(REPO, "logs", f"test_{tag}.log"), f"test_{tag}.log")
    up(log, f"eval_{tag}.log")


files = remote_files()
for model, general, tag in [
    (os.path.join(CK, "NESS_general_35.pth"), True, "ours_general"),
    (os.path.join(CK, "NESS_refinement_30.pth"), False, "ours_refinement"),
    (os.path.join(CK, "prof_general.pth"), True, "prof_general"),
    (os.path.join(CK, "prof_refinement.pth"), False, "prof_refinement"),
]:
    if f"metrics_{tag}.csv" in files:
        print("ALREADY_DONE", tag, flush=True)
        continue
    evaluate(model, general, tag)

combined = os.path.join(REPO, "results", "metrics.csv")
rows = []
for tag in ["ours_general", "ours_refinement", "prof_general", "prof_refinement"]:
    p = os.path.join(REPO, "results", f"metrics_{tag}.csv")
    if os.path.exists(p):
        for i, line in enumerate(open(p)):
            if i == 0:
                continue
            rows.append(tag + "," + line.strip())
with open(combined, "w") as f:
    f.write("model,dataset,MAE,adpF,adpE,S\n")
    for r in rows:
        f.write(r + "\n")
up(combined, "metrics.csv")
print("EVAL_DONE", flush=True)
