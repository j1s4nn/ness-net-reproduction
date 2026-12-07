import os, subprocess, sys, time, shutil
from huggingface_hub import hf_hub_download, upload_file, HfApi

REPO = "/content/NESS-Net"
CKPT = os.path.join(REPO, "checkpoints/a100")
TOKEN = open("/content/.hf_token").read().strip()
REPO_ID = "j1s4nn/ness-net-ours"
api = HfApi(token=TOKEN)
os.makedirs(CKPT, exist_ok=True)

LAST = os.path.join(CKPT, "last.pth")
LAST_MODEL = os.path.join(CKPT, "last_model.pth")
REF_LAST = os.path.join(CKPT, "refinement_last.pth")
GEN35 = os.path.join(CKPT, "NESS_general_35.pth")


def remote_files():
    try:
        return set(api.list_repo_files(REPO_ID, repo_type="model"))
    except Exception as e:
        print("REMOTE_LIST_FAIL", e, flush=True)
        return set()


def remote_size(name):
    try:
        info = api.get_paths_info(REPO_ID, [name], repo_type="model")
        if info:
            return info[0].size
    except Exception as e:
        print("GET_PATHS_INFO_FAIL", name, e, flush=True)
    try:
        mi = api.model_info(REPO_ID, files_metadata=True)
        for s in mi.siblings:
            if s.rfilename == name:
                return s.size
    except Exception as e:
        print("MODEL_INFO_FAIL", name, e, flush=True)
    return None


def up(local, remote):
    if not os.path.exists(local):
        print("MISSING", local, flush=True)
        return False
    size = os.path.getsize(local)
    for attempt in range(1, 6):
        try:
            upload_file(path_or_fileobj=local, path_in_repo=remote,
                        repo_id=REPO_ID, repo_type="model", token=TOKEN)
            rsize = remote_size(remote)
            if rsize == size:
                print(f"UPLOAD_OK {remote} {size}", flush=True)
                return True
            print(f"UPLOAD_VERIFY_MISMATCH {remote} local={size} remote={rsize}", flush=True)
        except Exception as e:
            print(f"UPLOAD_FAIL {remote} attempt={attempt} {e}", flush=True)
        time.sleep(min(60, 5 * (2 ** attempt)))
    return False


def epoch_of(path):
    try:
        import torch
        return int(torch.load(path, map_location="cpu", weights_only=False).get("epoch", 0))
    except Exception:
        return 0


def train(target):
    resume = ""
    if os.path.exists(REF_LAST):
        resume = "--resume ./checkpoints/a100/refinement_last.pth"
    cmd = ("python -u train.py --output_dir ./checkpoints/a100 --data_dir ./dataset "
           f"--general_model ./checkpoints/a100/NESS_general_35.pth --keep_teacher "
           f"--batchsize 4 --epoch {target} {resume}")
    print("TRAIN", target, flush=True)
    p = subprocess.Popen(cmd, shell=True, cwd=REPO, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, bufsize=1)
    for line in p.stdout:
        print(line, end="", flush=True)
    rc = p.wait()
    if rc != 0:
        raise RuntimeError(f"train.py failed rc={rc}")


def remote_epochs(files, prefix):
    out = []
    for f in files:
        if f.startswith(prefix) and f.endswith(".pth"):
            try:
                out.append(int(f[len(prefix):-4]))
            except ValueError:
                pass
    return out


files = remote_files()

if not os.path.exists(GEN35) and "general_35.pth" in files:
    hf_hub_download(repo_id=REPO_ID, filename="general_35.pth",
                    repo_type="model", local_dir="/content/hfckpt", token=TOKEN)
    shutil.copy("/content/hfckpt/general_35.pth", GEN35)
    print("DOWNLOADED general_35.pth", flush=True)

remote_max = max(remote_epochs(files, "refinement_e"), default=0)
if "refinement_30.pth" in files:
    remote_max = 0
local_epoch = epoch_of(REF_LAST) if os.path.exists(REF_LAST) else 0
print(f"LOCAL_EPOCH={local_epoch} REMOTE_MAX={remote_max}", flush=True)

if local_epoch < remote_max and "refinement_last.pth" in files:
    hf_hub_download(repo_id=REPO_ID, filename="refinement_last.pth",
                    repo_type="model", local_dir="/content/hfckpt", token=TOKEN)
    shutil.copy("/content/hfckpt/refinement_last.pth", REF_LAST)
    local_epoch = epoch_of(REF_LAST)
    print(f"DOWNLOADED refinement_last.pth epoch={local_epoch}", flush=True)

if not os.path.exists(LAST_MODEL) and os.path.exists(REF_LAST):
    import torch
    ckpt = torch.load(REF_LAST, map_location="cpu", weights_only=False)
    torch.save(ckpt.get("teacher") or ckpt.get("model"), LAST_MODEL)
    print("DERIVED last_model.pth from refinement_last.pth", flush=True)

for target in range(1, 31):
    if "refinement_30.pth" in files:
        print("REFINEMENT_ALREADY_DONE", flush=True)
        break
    if local_epoch < target:
        train(target)
        shutil.copy(LAST, REF_LAST)
        local_epoch = epoch_of(REF_LAST)
    else:
        print(f"ALREADY_AT target={target} local_epoch={local_epoch}", flush=True)
        continue

    ok_last = up(REF_LAST, "refinement_last.pth")
    ok_model = up(LAST_MODEL, f"refinement_e{target}.pth")
    if target == 30:
        up(os.path.join(CKPT, "NESS_refinement_30.pth"), "refinement_30.pth")
    if not (ok_last and ok_model):
        print(f"UPLOAD_INCOMPLETE target={target}", flush=True)
        sys.exit(2)
    print(f"SYNCED epoch={target}", flush=True)

print("REFINEMENT_CHUNKS_DONE", flush=True)
