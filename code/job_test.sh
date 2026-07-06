#!/bin/bash
#SBATCH --account=fmazen
#SBATCH --job-name="STREAmS-2 Test"
#SBATCH --constraint=MI250
#SBATCH --nodes=1
# #SBATCH --exclusive # Shared !
#SBATCH --ntasks-per-node=1
#SBATCH --gpus-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --threads-per-core=1
#SBATCH --time=1:00:00

module purge

module load PrgEnv-gnu-amd/8.6.0 
module load craype-accel-amd-gfx90a craype-x86-trento

export MPICH_GPU_SUPPORT_ENABLED=1

srun --ntasks-per-node=1 --cpus-per-task=8 --threads-per-core=1 -- ./streams_2.exe
