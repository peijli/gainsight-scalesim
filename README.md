# gainsight-scalesim
This project still in progress.

## Description
This repo contains the files to run the scale-sim-v2--based backend for the GainSight profiler. In python/, you will find the relevant scripts that process the data from scale-sim. In scale-sim-v2/ you will find a near-vanilla installation of the scale-sim-v2 project (see Installation for information on necessary changes). For more information on scale-sim, please see the original repo: https://github.com/scalesim-project/scale-sim-v2

## Installation
Clone the gainsight-scalesim repo:
```
git clone https://code.stanford.edu/tambe-lab/gainsight-scalesim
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
Before running the data extraction script (run.py), you need to have generated trace CSV files from scale-sim. You can follow the instructions on their page, but the command is also pasted below. I used scale-sim-v2/configs/gainsight.cfg and topologies/gainsight/resnet-50.csv for initial testing. You should change the parameters (PE array size, SRAM size, etc.) in gainsight.cfg for your specific run.
```
python3 <scale_sim_repo_root>/scalesim/scale.py -t <path_to_topology_file> -c <path_to_config_file> -p <path_to_output_directory/>
```
Then you can use run.py as follows to generate data in an output directory of your choosing; a subdirectory mirroring the name of the scale-sim configuration will automatically be generated within the output directory you specify. Note that the path_to_trace_outputs is the folder which you specified as the output of scale.py in the previous step.
```
cd gainsight-scalesim/python
python3 run.py -s <path_to_trace_outputs_directory/> -o <path_to_output_directory/>
```
