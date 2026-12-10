#!/bin/bash
#SBATCH --account=cad17326
#SBATCH --job-name="Streams2-insitu"
#SBATCH --constraint=MI250
#SBATCH --nodes=4
#SBATCH --ntasks=16
#SBATCH --ntasks-per-node=4
#SBATCH --gpus-per-node=4
#SBATCH --exclusive
#SBATCH --time=0:10:00

module purge
module load PrgEnv-gnu-amd/8.6.0
module load craype-accel-amd-gfx90a craype-x86-trento
module load rocm/6.4.3
module load cray-python
module list

export MPICH_GPU_SUPPORT_ENABLED=1
export ANARI_LIBRARY=barney_hip
export H=/lus/home/CT6/cad17326/fmazen
export LD_LIBRARY_PATH=$H/cgpu/barney/build-rel:$LD_LIBRARY_PATH
export PVBASE=$H/cgpu/paraview/build/bin
export PYTHONPATH=~/cgpu/pynari/build:$PYTHONPATH
export CATALYST_IMPLEMENTATION_NAME=paraview
export CATALYST_IMPLEMENTATION_PATHS=$H/cgpu/paraview/build/lib64/catalyst

cd $H/cgpu/STREAmS-2/code

# Pipeline settings
export PV_VISKORES=1
# export PV_RENDERING="OpenGL"
# export PV_RENDERING="Ospray"
export PV_RENDERING="ANARI"
# export PV_PIPELINE="Surface"
export PV_PIPELINE="Contour"
# export PV_PIPELINE="Volume"

export PV_FILE_EXPORT=1
# export PV_MEMORY_TRACE=1
export VISKORES_DEVICE=Kokkos

rm -fr datasets

srun --ntasks=16 --ntasks-per-node=4 --cpus-per-task=8 --threads-per-core=1 \
  --gpus-per-task=1 --gpu-bind=closest -- \
  "$H/cgpu/STREAmS-2/code/streams_2.exe"
