# he-tmd-dataset

Repository for recreating a DFT dataset for the high-entropy transition metal dichalcogenide $(\text{W},\text{Mo},\text{Ta})(\text{S},\text{Se},\text{Te})_2$ system described in [our paper here](https://google.com/).

**This repo is a work in progress!!**

## Requirements

- Python 3.11 or greater
    - This may work fine on earlier Python versions, but it's not guaranteed
- VASP 5.6.1 or greater
    - VASP 5.6.1 added support for `LATTICE_CONSTRAINTS` with `ISIF=4,5`, which is necessary for relaxation with a fixed out-of-plane lattice parameter. See its entry in the VASP wiki [here](https://vasp.at/wiki/LATTICE_CONSTRAINTS)

## Environment setup

We recommend using `venv` to set up the environment, but use whatever tooling you want.

1. Clone the repository

```shell
git clone https://github.com/jwjeffr/he-tmd-dataset.git
cd he-tmd-dataset
```

2. Make the virtual environment, activate it, and install the dependencies:

```shell
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Create a `.env` file

Modify `example.env` to match the VASP environment variables in your current system. On Clemson's Palmetto cluster, this looks like:

```shell
ASE_VASP_COMMAND=mpirun vasp_std
VASP_PP_PATH=/software/commercial/vasp/vasp_es/VASP/6.2.1/
OMP_NUM_THREADS=...
```

Then, once modified, copy it to `.env`:

```shell
cp example.env .env
```

## Data generation

1. Create the monolayer samples:

```shell
python make-samples.py
```

2. Modify the headers of `md-vasp.slurm` and `relax-vasp.slurm` to match your current environment. On Clemson's Palmetto cluster, this looks like:

```shell
#!/bin/bash 

#SBATCH --job-name alloy
#SBATCH --nodes=1
#SBATCH --tasks-per-node=1
#SBATCH --gpus-per-node a100:1
#SBATCH --cpus-per-task=2
#SBATCH --mem=32GB
#SBATCH --time=72:00:00
#SBATCH --constraint=chip_manufacturer_intel

module purge
module use /software/commercial/vasp/vasp_es/VASP/slurm/modulefiles
module load vasp.6.6.0.vtst-gpu
module load anaconda3
```

3. Submit the relaxation jobs:

```shell
python submit-md-jobs.py
```

4. Submit the molecular dynamics jobs:

**CAUTION**: Only submit these once the relaxation jobs are done!

```shell
python submit-relaxation_jobs.py
```

5. Convert VASP OUTCARs to `xyz` files. The former is proprietary, while the latter is not:

```shell
python convert-outcars.py
```

# Acknowledgements

This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of Workforce Development for Teachers and Scientists, Office of Science Graduate Student Research (SCGSR) program. The SCGSR program is administered by the Oak Ridge Institute for Science and Education for the DOE under contract number DE‐SC0014664.

Additionally, this material is based on work supported by the National Science Foundation under Grant Nos. MRI# 2024205, MRI# 1725573, and CRI# 2010270 for allotment of compute time on the Clemson University Palmetto Cluster.