import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

R = "/content/NESS-Net"
OUT = "/content/figs"
os.makedirs(OUT, exist_ok=True)
DATASETS = ["NJU2K_Test", "NLPR_Test", "LFSD", "DES", "SSD", "SIP", "STERE", "DUTLF-Depth", "ReDWeb-S"]
COLS = [
    ("RGB", f"{R}/dataset/test_data/img/{{ds}}"),
    ("Depth", f"{R}/dataset/test_data/depth/{{ds}}"),
    ("GT", f"{R}/dataset/test_data/gt/{{ds}}"),
    ("Ours (Gen)", f"{R}/results/ours_general/{{ds}}"),
    ("Ours (Ref)", f"{R}/results/ours_refinement/{{ds}}"),
    ("Prof (Ref)", f"{R}/results/prof_refinement/{{ds}}"),
]


def find(d, stem):
    if not os.path.isdir(d):
        return None
    for ext in [".png", ".jpg", ".jpeg", ".bmp"]:
        p = os.path.join(d, stem + ext)
        if os.path.exists(p):
            return p
    for f in os.listdir(d):
        if os.path.splitext(f)[0] == stem:
            return os.path.join(d, f)
    return None


for ds in DATASETS:
    img_dir = f"{R}/dataset/test_data/img/{ds}"
    if not os.path.isdir(img_dir):
        print("SKIP", ds, flush=True)
        continue
    stems = sorted(os.path.splitext(f)[0] for f in os.listdir(img_dir))
    if len(stems) > 3:
        stems = [stems[0], stems[len(stems) // 2], stems[-1]]
    fig, axes = plt.subplots(len(stems), len(COLS), figsize=(12, 2.15 * len(stems)))
    if len(stems) == 1:
        axes = axes[None, :]
    for i, stem in enumerate(stems):
        for j, (title, pat) in enumerate(COLS):
            ax = axes[i, j]
            p = find(pat.format(ds=ds), stem)
            if p:
                ax.imshow(Image.open(p).convert("RGB").resize((224, 224)))
            else:
                ax.text(0.5, 0.5, "missing", ha="center", va="center", fontsize=8)
            ax.axis("off")
            if i == 0:
                ax.set_title(title, fontsize=9)
    fig.suptitle(ds, fontsize=11)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT, ds + ".png"), dpi=180, bbox_inches="tight")
    plt.close(fig)
    print("FIG", ds, flush=True)

import shutil
shutil.make_archive("/content/figs", "zip", OUT)
print("FIGS_ALL_DONE", flush=True)
