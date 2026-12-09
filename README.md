# GainSight SCALE-Sim-v2 Backend

This repository is our fork of the SCALE-Sim-v2 project, which is a simulator for evaluating the performance of deep learning accelerators, as a backend for the GainSight profiler.

> [!important]
> **Relationship to SCALE-Sim v2.** The `scale-sim-v2/` directory contains a vendored copy of [SCALE-Sim v2](https://github.com/scalesim-project/scale-sim-v2) by the SCALE-Sim Project, imported from upstream commit [`213cd1b`](https://github.com/scalesim-project/scale-sim-v2/commit/213cd1b) (February 2025).
> GainSight modified `scalesim/scale.py` to keep the memory access traces, and added GainSight-specific configuration and topology files. Everything else under `scale-sim-v2/` is unchanged upstream code.
> This repository was started as a standalone repository rather than a GitHub fork, so it does not share git history with upstream.
>
> SCALE-Sim v2 is distributed under the MIT License, Copyright (c) 2024 SCALE-Sim Project; see [`scale-sim-v2/LICENSE`](scale-sim-v2/LICENSE).
> All credit for the simulator itself goes to the SCALE-Sim authors. Please cite their work (see [Citation](#citation)) whenever you use this backend.

## Description
This repo contains the files to run the scale-sim-v2-based backend for the GainSight profiler. In python/, you will find the relevant scripts that process the data from scale-sim. In scale-sim-v2/ you will find a near-vanilla installation of the scale-sim-v2 project (see Installation for information on necessary changes). 
For more information on scale-sim, please see the original repo: https://github.com/scalesim-project/scale-sim-v2

## Installation

> [!note]
> **Inside GainSight**, no separate installation is needed. [GainSight's `pyproject.toml`](https://github.com/peijli/gainsight/blob/master/pyproject.toml) installs `scale-sim-v2/` from this checkout in editable mode, together with the dependencies of the scripts in `python/`, when you run `uv sync` in the GainSight repository root (see the [installation guide](https://github.com/peijli/gainsight/wiki/Installation#7-install-python-dependencies)).
> Do not install `scalesim` from PyPI for GainSight: that is upstream SCALE-Sim v2 without GainSight's change that keeps the memory access traces.
>
> The steps below are for using this repository on its own.

Clone the gainsight-scalesim repo:
```
git clone https://github.com/peijli/gainsight-scalesim
```
If you are not using the included scale-sim files, you need to clone the scale-sim-v2 repo separately:

```plaintext
git clone https://github.com/scalesim-project/scale-sim-v2.git
```
Note that you will need to change line 34 of scalesim/scale.py to set `save_disk_space=False` in order to get the memory access traces.

Then, enter the scale-sim-v2 directory and follow the commands to install scale-sim:

```
pip3 install -r requirements.txt
pip3 install scalesim
```
If you are unable to get the scalesim package, you can install from source after installing the requirements:
```
python3 setup.py install
```

## Usage
Before running the data extraction script (run.py), you need to have generated trace CSV files from scale-sim. 
You can follow the instructions on their page, but the command is also pasted below. 
We used scale-sim-v2/configs/gainsight.cfg and topologies/gainsight/resnet-50.csv for initial testing. 
You should change the parameters (PE array size, SRAM size, etc.) in gainsight.cfg for your specific run.
```
python3 <scale_sim_repo_root>/scalesim/scale.py -t <path_to_topology_file> -c <path_to_config_file> -p <path_to_output_directory/>
```
Then you can use run.py as follows to generate data in an output directory of your choosing; a subdirectory mirroring the name of the scale-sim configuration will automatically be generated within the output directory you specify. Note that the path_to_trace_outputs is the folder which you specified as the output of scale.py in the previous step.
```
cd gainsight-scalesim/python
python3 run.py -s <path_to_trace_outputs_directory/> -o <path_to_output_directory/>
```

## Citation

Please cite the following paper if you use the original scale-sim-v2 code:
```bibtex
@inproceedings{samajdar2020systematic,
  title={A systematic methodology for characterizing
    scalability of DNN accelerators using SCALE-sim},
  author={Samajdar, Ananda and Joseph, Jan Moritz and
    Zhu, Yuhao and Whatmough, Paul and Mattina, Matthew
    and Krishna, Tushar},
  booktitle={2020 IEEE International Symposium on Performance
    Analysis of Systems and Software (ISPASS)},
  pages={58--68},
  year={2020},
  organization={IEEE}
}
```

If you use the GainSight-specific fork of scale-sim, please cite the following paper:

```bibtex
@misc{gainsight,
    title={GainSight: Application-Guided Profiling for Composing Heterogeneous On-Chip Memories in AI Hardware Accelerators}, 
    author={Peijing Li and Matthew Hung and Yiming Tan and Konstantin Hoßfeld and Jake Cheng Jiajun and Shuhan Liu and Lixian Yan and Xinxin Wang and H. -S. Philip Wong and Thierry Tambe},
    year={2025},
    eprint={2504.14866},
    archivePrefix={arXiv},
    primaryClass={cs.AR},
    url={https://doi.org/10.48550/arXiv.2504.14866}, 
}
```