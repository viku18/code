# code

Source code accompanying the GPU-accelerated WCET analysis and MLWCET for MCS work at TU Dresden.

This repository contains the implementation, CUDA sample baselines, and
experimental artifacts used in the paper / thesis on **Worst-Case Execution
Time (WCET) estimation for GPU programs and WCET on MCS**.

## Contents

| Directory | Description |
|---|---|
| `GPU_WCET/` | Core GPU-WCET analysis framework: timing model, CUDA kernels, measurement harness, and scripts for computing WCET bounds. |
| `GPU_WCET/code/Samples/` | Baseline CUDA samples (Mersenne Twister, conjugate gradient, etc.) used as benchmarks. |
| `GPU_WCET/code/rtx_code/` | Experiments on the NVIDIA RTX platform, including Gram–Schmidt and conjugate-gradient variants. |
| `MLWCET/` | Machine-learning-based WCET prediction on MCS (submodule: [wcet.git](https://gitlab.hrz.tu-chemnitz.de/viku116e--tu-dresden.de/wcet.git)). |

## Requirements

- NVIDIA GPU with CUDA toolkit (tested with CUDA 11.x / 12.x)
- A C++17 compiler (`g++` or `nvcc`)
- `make` or CMake
- Python 3.8+ (for analysis scripts)

## Quick start

```bash
git clone --recursive https://github.com/viku18/code.git
cd code/GPU_WCET/code/Samples/4_CUDA_Libraries
make
./conjugateGradient
