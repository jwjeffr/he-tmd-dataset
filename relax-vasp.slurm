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

source "$SLURM_SUBMIT_DIR/venv/bin/activate"

python "$SLURM_SUBMIT_DIR/relax-vasp.py"
