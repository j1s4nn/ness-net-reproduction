# NESS-Net Reproduction on G4 and L4 GPUs

Independent reproduction of **NESS-Net** for RGB-D salient object detection, trained on G4 and L4 GPUs.

**Author:** Md Jisan Hossen ([j1s4nn](https://github.com/j1s4nn))

**DOI:** [10.5281/zenodo.24913705](https://doi.org/10.5281/zenodo.24913705)

**Topics:** Computer Vision · Artificial Intelligence · Deep Learning · RGB-D Salient Object Detection · Reproduction

![Qualitative results](figures/NJU2K_Test.png)

## Results

Mean over nine RGB-D benchmarks:

| Model | S-measure | MAE |
|---|---|---|
| General stage | 0.866 | 0.049 |
| Refinement stage | 0.872 | 0.047 |

Per-dataset metrics for all four models: [`results/metrics.csv`](results/metrics.csv).

## Checkpoints and artifacts

All retrained artifacts are public on Hugging Face:

| Artifact | Link |
|---|---|
| General checkpoint | https://huggingface.co/j1s4nn/ness-net-ours/blob/main/general_35.pth |
| Refinement checkpoint | https://huggingface.co/j1s4nn/ness-net-ours/blob/main/refinement_30.pth |
| Metrics | https://huggingface.co/j1s4nn/ness-net-ours/blob/main/metrics.csv |
| Report (PDF) | https://huggingface.co/j1s4nn/ness-net-ours/blob/main/report.pdf |
| Model repository | https://huggingface.co/j1s4nn/ness-net-ours |

## Report

[`report/main.pdf`](report/main.pdf) — 12 pages: training protocol, paper-vs-reproduction tables, code–paper audit, workflow, and nine qualitative grids.

## Reproduction

- General stage: 35 epochs, Swin-B ImageNet initialization, scribble supervision. Epochs 1–20 on a G4 (102 GB); epochs 21–35 on an L4 (24 GB).
- Refinement stage: 30 epochs on an L4, using the authors' released `gt_refinement` pseudo-labels.
- Batch size 4, Adam, learning rate 5e-5, 384×384 inputs, seed 42.
- Checkpoints were synchronized to Hugging Face every three epochs (general) or every epoch (refinement); the Colab runtime was held by a long-lived CLI session.

The training data and the professor's comparison checkpoints are kept privately in the project workspace and are not redistributed here.

## Attribution

Method, paper, and original code: **Yunping Zheng, Hao Li, Shiqiang Shu, Ke Xu, Mudar Sarem**, *NESS-Net: An NAMLab Edge-Guided and Scribble-Supervised Swin-Transformer Net for RGB-D Salient Object Detection*, IEEE TCSVT 36(7), 2026. DOI: [10.1109/TCSVT.2026.3673067](https://doi.org/10.1109/TCSVT.2026.3673067).

Code fork used for the reproduction: https://github.com/j1s4nn/NESS-Net

This repository contains my retrained checkpoints, report, figures, and orchestration scripts. It is an independent reproduction; it does not claim the method or the original implementation. The upstream code has no license and is not redistributed here.

## Cite

If you use this reproduction, cite the archived report:

Md Jisan Hossen. *NESS-Net Reproduction on G4 and L4 GPUs: Training, Evaluation, and a Code–Paper Audit for RGB-D Salient Object Detection.* Zenodo, 2026. DOI: [10.5281/zenodo.24913705](https://doi.org/10.5281/zenodo.24913705)

## License

- Report, figures, and metrics: CC BY 4.0 (see [`LICENSE`](LICENSE)).
- Scripts: MIT (see [`LICENSE-CODE`](LICENSE-CODE)).
- Third-party attribution: see [`NOTICE`](NOTICE).
