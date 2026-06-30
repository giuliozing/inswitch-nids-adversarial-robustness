# Assessing the Robustness of In-Switch Neural Networks Against Adversarial DDoS Attacks

Reproduction code for the paper:

> **G. Zingrillo, E. Paolini, N. Andriolli, F. Paolucci, F. Cugini, G. Contestabile,
> P. Castoldi, L. De Marinis,** *"Assessing the Robustness of In-Switch Neural Networks
> Against Adversarial DDoS Attacks"*, **OECC/PSC 2025**.

We study the adversarial robustness of **LUT-distilled, integer-quantized DNNs** for
in-switch intrusion detection, and compare them against their **full-precision**
counterparts under a white-box (**EAD**) and a black-box (**Boundary**) attack, using
random Gaussian noise as a baseline. The main finding: the input **quantization**
required by the LUT-distillation deployment method is itself an effective adversarial
defense.

- **Dataset:** 5G-NIDD (6 TCP attacks: GoldenEye, Slowloris, SYNflood, SYNScan, TCPConnect, Torshammer)
- **Features (8):** IP `length`, IP `ttl`, TCP `length`, TCP `ack`, TCP `src_port`, TCP `dst_port`, TCP `window_size`, packet `timestamp`
- **Models:** hierarchical DNN of cascaded 2-input subnetworks, DoReFa-quantized (2/6/8-bit) and full-precision

## Key result

The full-precision model (base accuracy 99.2%) collapses toward 0% (EAD) / 30%
(Boundary) under perturbation, while the quantized model (base accuracy 98.5%) retains
**88%** (EAD) and **77%** (Boundary) — staying above the random-noise baseline for EAD.

| | EAD (white-box) | Boundary (black-box) |
|---|---|---|
| Full-precision | ![EAD](docs/figures/EAD_reduction.png) | ![Boundary](docs/figures/Boundary_reduction.png) |

## Repository structure

```
modelliScript/        # DNN definitions (quantized + full-precision, 2-input building block)
packetManagement/     # 5G-NIDD parsing & preprocessing into .hkl datasets
performance/          # robust-accuracy results (JSON) used to draw the figures
docs/figures/         # rendered result figures
utils.py              # feature dictionary, scaling, normalization & padding
addestraModello*.py   # training entry points (quantized / full-precision)
EADAttack.py          # EAD white-box attack (foolbox)
boundaryAttack.py     # Boundary black-box attack (foolbox)
noiseTester.py        # Gaussian-noise robustness baseline
LUT*.py               # LUT distillation + software LUT simulator
plot*Noise.py / performancePlotter.py   # plotting
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt   # Python 3.10
```

## Data (not included)

The 5G-NIDD raw captures, the serialized `.hkl` datasets and the trained `.h5` models
are **not committed** (size + dataset license). Download 5G-NIDD from its official
source (Samarakoon et al., 2022 — IEEE DataPort / arXiv:2212.01298) and regenerate the
artifacts with the workflow below.

## Reproducing the paper

### Figures from the committed results (no GPU needed)
The robust-accuracy curves used in the paper are committed under `performance/`
(`modelloTCPCompleto*` = quantized, `modelloTCPNonQuantizzato*` = full-precision,
`*Noise*` = Gaussian-noise baseline). Redraw them with:

```bash
python performancePlotter.py     # accuracy vs perturbation magnitude
python plotEADNoise.py           # EAD vs noise
python plotBoundaryNoise.py      # Boundary vs noise
```

### Full pipeline (from raw captures)
```bash
python packetManagement/0_reader.py                                   # pcap -> per-flow .data
python packetManagement/1_preprocessing.py --flow_length 1 --time_window 1   # -> .hkl
python addestraModelloBinarioCompleto.py     # train quantized model
python addestraModelloNonQuantizzato.py      # train full-precision model
python EADAttack.py                          # white-box robustness
python boundaryAttack.py                     # black-box robustness
python noiseTester.py                        # noise baseline
```

Some scripts prompt interactively for the model name and feature count so the same
code serves the 2/6/8-bit and 2/6/8-feature variants.

## Acknowledgements

Funded by the European Commission Horizon Europe SNS JU **NATWORK** project (g.a. No.
101139285), with partial support from EU **SmartEdge** (g.a. 101092908) and the Italian
MUR **FoReLab** project. Carried out at CNIT and Scuola Superiore Sant'Anna, Pisa.

This repository is part of a broader research internship — see
[`cnit-internship-inswitch-nids`](https://github.com/giuliozing/cnit-internship-inswitch-nids).

## License

Code released under the [MIT License](LICENSE). The 5G-NIDD dataset remains under its
own license and must be obtained from the official source.
