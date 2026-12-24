#!/bin/bash
#SBATCH --account=cad17326
#SBATCH --job-name="Bench"
#SBATCH --constraint=MI250
#SBATCH --nodes=8
#SBATCH --ntasks=32
#SBATCH --ntasks-per-node=4
#SBATCH --gpus-per-node=4
#SBATCH --exclusive
#SBATCH --time=0:30:00

module purge
module load PrgEnv-gnu-amd/8.6.0
module load craype-accel-amd-gfx90a craype-x86-trento
module load rocm/6.4.3 cray-mpich/9.0.1
module load cray-python
module list

export MPICH_GPU_SUPPORT_ENABLED=1
export ANARI_LIBRARY=barney_hip
export H=/lus/home/CT6/cad17326/fmazen
export LD_LIBRARY_PATH=$H/cgpu/barney/build-rel:$H/cgpu/catalyst/build/install/lib64/:$H/cgpu/ospray-2.12.0.x86_64.linux/lib/cmake/ospray-2.12.0/lib/:$LD_LIBRARY_PATH
export PVBASE=$H/cgpu/paraview/build/bin
export PYTHONPATH=~/cgpu/pynari/build:$PYTHONPATH
export CATALYST_IMPLEMENTATION_NAME=paraview
export CATALYST_IMPLEMENTATION_PATHS=$H/cgpu/paraview/build/lib64/catalyst
export OSMESA_LIB=/opt/software/gaia/prod/6.0.0/__spack_path_placeholder__/__spack_path_placeholder__/__spack_path_placeholder__/__spack_path_plac/mesa-25.0.5-gcc-14.2.1-vx2j/lib
export LD_LIBRARY_PATH="$OSMESA_LIB${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

cd $H/cgpu/STREAmS-2/code

export PV_VISKORES=1
export PV_RENDERING="ANARI"
export PV_PIPELINE="Contour"
export PV_BENCH=1

# export PV_FILE_EXPORT=1
# export PV_MEMORY_TRACE=1
export VISKORES_DEVICE=Kokkos


echo "*** ANARI VISKORES ***"
srun --ntasks=32 --ntasks-per-node=4 --cpus-per-task=8 --threads-per-core=1 --gpus-per-task=1 --gpu-bind=closest -- "$H/cgpu/STREAmS-2/code/streams_2.exe"

export PV_VISKORES=0
export PV_RENDERING="ANARI"
echo "*** ANARI no VISKORES ***"
srun --ntasks=32 --ntasks-per-node=4 --cpus-per-task=8 --threads-per-core=1 --gpus-per-task=1 --gpu-bind=closest -- "$H/cgpu/STREAmS-2/code/streams_2.exe"

export PV_RENDERING="OpenGL"
echo "*** OpenGL osmesa no VISKORES ***"
srun --ntasks=32 --ntasks-per-node=4 --cpus-per-task=8 --threads-per-core=1 --gpus-per-task=1 --gpu-bind=closest -- "$H/cgpu/STREAmS-2/code/streams_2.exe"

export PV_VISKORES=1
echo "*** OpenGL osmesa VISKORES ***"
srun --ntasks=32 --ntasks-per-node=4 --cpus-per-task=8 --threads-per-core=1 --gpus-per-task=1 --gpu-bind=closest -- "$H/cgpu/STREAmS-2/code/streams_2.exe"

export PV_RENDERING="Ospray"
echo "*** Ospray VISKORES ***"
srun --ntasks=32 --ntasks-per-node=4 --cpus-per-task=8 --threads-per-core=1 --gpus-per-task=1 --gpu-bind=closest -- "$H/cgpu/STREAmS-2/code/streams_2.exe"
