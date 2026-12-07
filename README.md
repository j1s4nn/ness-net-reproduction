<div align="center">

<img src="assets/social-preview.png" alt="NESS-Net Reproduction on G4 and L4 GPUs" width="900">

# NESS-Net Reproduction on G4 and L4 GPUs

**Independent reproduction of NESS-Net for RGB-D salient object detection**

Md Jisan Hossen · Nanjing University of Information Science and Technology (NUIST)

<p>
<a href="https://github.com/j1s4nn/ness-net-reproduction"><img src="assets/buttons/github.svg" height="48" alt="GitHub"></a>
<a href="https://huggingface.co/j1s4nn/ness-net-ours"><img src="assets/buttons/huggingface.svg" height="48" alt="Hugging Face"></a>
<a href="https://huggingface.co/j1s4nn/ness-net-ours/blob/main/report.pdf"><img src="assets/buttons/report.svg" height="48" alt="Report PDF"></a>
<a href="https://doi.org/10.5281/zenodo.24913705"><img src="assets/buttons/zenodo.svg" height="48" alt="Zenodo DOI"></a>
<a href="https://j1s4nn.github.io/ness-net-reproduction/"><img src="assets/buttons/website.svg" height="48" alt="Website"></a>
<a href="https://huggingface.co/j1s4nn/ness-net-ours/blob/main/metrics.csv"><img src="assets/buttons/metrics.svg" height="48" alt="Metrics CSV"></a>
</p>

</div>

## Highlights

- Both stages retrained on **G4** and **L4** GPUs; general stage 35 epochs, refinement 30 epochs.
- **12-page report** with paper-vs-reproduction tables, a code–paper audit, workflow, and nine qualitative grids.
- Public checkpoints, metrics, and logs on **Hugging Face**; archived report with a **Zenodo DOI**.
- Refinement stage uses the authors' released `gt_refinement` pseudo-labels, not labels regenerated from this model.

## Results

Mean over nine RGB-D benchmarks:

| Stage | S-measure | MAE |
|---|---:|---:|
| General | 0.866 | 0.049 |
| Refinement | **0.872** | **0.047** |

### S-measure by dataset

| Dataset | Paper Gen | Ours Gen | Δ | Paper Ref | Ours Ref | Δ |
|---|---:|---:|---:|---:|---:|---:|
| NJU2K | 0.888 | 0.893 | +0.005 | 0.927 | 0.898 | **-0.029** |
| NLPR | 0.904 | 0.908 | +0.004 | 0.908 | 0.912 | +0.004 |
| LFSD | 0.855 | 0.853 | -0.002 | 0.867 | 0.869 | +0.002 |
| SIP | 0.862 | 0.867 | +0.005 | 0.871 | 0.875 | +0.004 |
| SSD | 0.842 | 0.854 | +0.012 | 0.855 | 0.855 | 0.000 |
| ReDWeb-S | 0.716 | 0.728 | +0.012 | 0.727 | 0.740 | **+0.013** |
| DUTLF-Depth | 0.894 | 0.899 | +0.005 | 0.910 | 0.905 | -0.005 |
| STERE | 0.878 | 0.886 | +0.008 | 0.881 | 0.886 | +0.005 |
| DES | 0.905 | 0.909 | +0.004 | 0.923 | 0.909 | -0.014 |
| **Average** | **0.860** | **0.866** | **+0.006** | **0.874** | **0.872** | **-0.002** |

### MAE by dataset

Lower is better.

| Dataset | Paper Gen | Ours Gen | Δ | Paper Ref | Ours Ref | Δ |
|---|---:|---:|---:|---:|---:|---:|
| NJU2K | 0.039 | 0.040 | +0.001 | 0.035 | 0.037 | +0.002 |
| NLPR | 0.024 | 0.024 | 0.000 | 0.023 | 0.023 | 0.000 |
| LFSD | 0.065 | 0.067 | +0.002 | 0.058 | 0.060 | +0.002 |
| SIP | 0.048 | 0.048 | 0.000 | 0.044 | 0.045 | +0.001 |
| SSD | 0.051 | 0.046 | **-0.005** | 0.045 | 0.046 | +0.001 |
| ReDWeb-S | 0.116 | 0.116 | 0.000 | 0.113 | 0.110 | **-0.003** |
| DUTLF-Depth | 0.041 | 0.039 | -0.002 | 0.033 | 0.037 | +0.004 |
| STERE | 0.043 | 0.042 | -0.001 | 0.041 | 0.041 | 0.000 |
| DES | 0.022 | 0.023 | +0.001 | 0.019 | 0.023 | +0.004 |
| **Average** | **0.050** | **0.049** | **-0.001** | **0.046** | **0.047** | **+0.001** |

### Stage-wise change

| Dataset | S (Gen) | S (Ref) | ΔS | ΔMAE |
|---|---:|---:|---:|---:|
| NJU2K | 0.893 | 0.898 | +0.005 | +0.002 |
| NLPR | 0.908 | 0.912 | +0.003 | +0.001 |
| LFSD | 0.853 | 0.869 | **+0.016** | **+0.007** |
| SIP | 0.867 | 0.875 | +0.008 | +0.003 |
| SSD | 0.854 | 0.855 | +0.001 | +0.001 |
| ReDWeb-S | 0.728 | 0.740 | +0.012 | +0.006 |
| DUTLF-Depth | 0.899 | 0.905 | +0.007 | +0.002 |
| STERE | 0.886 | 0.886 | 0.000 | +0.001 |
| DES | 0.909 | 0.909 | 0.000 | +0.000 |
| **Average** | **0.866** | **0.872** | **+0.006** | **+0.003** |

> Δ values are computed from unrounded metrics; three-decimal subtractions may differ by one unit in the last place.

## Qualitative results

Three samples per benchmark: RGB, depth, ground truth, general stage, refinement stage, and the professor's released refinement checkpoint (comparison only).

<table>
<tr>
<td width="50%"><img src="figures/NJU2K_Test.png" alt="NJU2K qualitative results"></td>
<td width="50%"><img src="figures/NLPR_Test.png" alt="NLPR qualitative results"></td>
</tr>
<tr>
<td width="50%"><img src="figures/LFSD.png" alt="LFSD qualitative results"></td>
<td width="50%"><img src="figures/DES.png" alt="DES qualitative results"></td>
</tr>
<tr>
<td width="50%"><img src="figures/SSD.png" alt="SSD qualitative results"></td>
<td width="50%"><img src="figures/SIP.png" alt="SIP qualitative results"></td>
</tr>
<tr>
<td width="50%"><img src="figures/STERE.png" alt="STERE qualitative results"></td>
<td width="50%"><img src="figures/DUTLF-Depth.png" alt="DUTLF-Depth qualitative results"></td>
</tr>
</table>

<p align="center"><img src="figures/ReDWeb-S.png" alt="ReDWeb-S qualitative results" width="70%"></p>

## Training and hardware

| Stage | Device | Epochs | Wall-clock |
|---|---|---:|---:|
| General (1–20) | G4 102 GB | 20 | 24 min |
| General (21–35) | L4 24 GB | 15 | 2.0 h |
| Refinement (1–30) | L4 24 GB | 30 | 3.3 h |

- Swin-B ImageNet initialization; scribble supervision for the general stage.
- Refinement uses the authors' released `gt_refinement` pseudo-labels and an EMA teacher.
- Batch size 4, Adam, LR 5e-5, 384×384 inputs, seed 42.
- Checkpoints uploaded every three epochs (general) or every epoch (refinement).

## Checkpoints and artifacts

| Artifact | Link |
|---|---|
| General checkpoint | [general_35.pth](https://huggingface.co/j1s4nn/ness-net-ours/blob/main/general_35.pth) |
| Refinement checkpoint | [refinement_30.pth](https://huggingface.co/j1s4nn/ness-net-ours/blob/main/refinement_30.pth) |
| Metrics | [metrics.csv](https://huggingface.co/j1s4nn/ness-net-ours/blob/main/metrics.csv) |
| Report (12 pages) | [report.pdf](https://huggingface.co/j1s4nn/ness-net-ours/blob/main/report.pdf) |
| Model repository | [j1s4nn/ness-net-ours](https://huggingface.co/j1s4nn/ness-net-ours) |
| Archived report | [DOI 10.5281/zenodo.24913705](https://doi.org/10.5281/zenodo.24913705) |

## Quick start

```python
import torch

state = torch.load("general_35.pth", map_location="cpu")
model.load_state_dict(state)
```

The refinement checkpoint stores the EMA teacher weights used for inference, following the released NESS-Net implementation.

## Cite

If you use this reproduction, cite the archived report:

Md Jisan Hossen. *NESS-Net Reproduction on G4 and L4 GPUs: Training, Evaluation, and a Code–Paper Audit for RGB-D Salient Object Detection.* Zenodo, 2026. DOI: [10.5281/zenodo.24913705](https://doi.org/10.5281/zenodo.24913705)

Original paper:

```bibtex
@article{zheng2026ness,
  title   = {{NESS-Net}: An {NAMLab} Edge-Guided and Scribble-Supervised
             {Swin-Transformer} Net for {RGB-D} Salient Object Detection},
  author  = {Zheng, Yunping and Li, Hao and Shu, Shiqiang and Xu, Ke and Sarem, Mudar},
  journal = {IEEE Transactions on Circuits and Systems for Video Technology},
  volume  = {36}, number = {7}, pages = {9987--10002}, year = {2026},
  doi     = {10.1109/TCSVT.2026.3673067}
}
```

## Attribution and license

Method, paper, and original code: the NESS-Net authors. The upstream code has no license and is not redistributed here. The retrained checkpoints, report, figures, metrics, and scripts are mine.

- Report, figures, metrics: CC BY 4.0 — see [`LICENSE`](LICENSE)
- Scripts: MIT — see [`LICENSE-CODE`](LICENSE-CODE)
- Third-party attribution — see [`NOTICE`](NOTICE)
