# cp makefile_megara.inc makefile.inc
# make -j

export HIP_VISIBLE_DEVICES=0
export LD_PRELOAD="$HOME/opt/mpi-rocm/lib/libmpi.so.40.40.7"
export LD_LIBRARY_PATH="$HOME/opt/mpi-rocm/lib:/opt/rocm/core-10.1/lib:/home/sciviz/dev/catalyst-gpu/barney/build:/home/sciviz/dev/catalyst-gpu/ANARI-SDK/install/lib:$LD_LIBRARY_PATH"
export HWLOC_COMPONENTS=-opencl
export PATH="$HOME/opt/mpi-rocm/bin:$PATH"
export ANARI_LIBRARY=barney_hip
export CATALYST_IMPLEMENTATION_NAME=paraview
#export CATALYST_IMPLEMENTATION_PATHS=/home/sciviz/dev/catalyst-gpu/paraview/build/lib/catalyst # Debug
export CATALYST_IMPLEMENTATION_PATHS=/home/sciviz/dev/catalyst-gpu/paraview/build-release/lib/catalyst

# Pipeline settings
export PV_VISKORES=1
# export PV_RENDERING="OpenGL"
# export PV_RENDERING="Ospray"
export PV_RENDERING="ANARI"
# export PV_PIPELINE="Surface"
export PV_PIPELINE="Contour"
# export PV_PIPELINE="Volume"

# export PV_MEMORY_TRACE=1
export VISKORES_DEVICE=Kokkos

rm -fr datasets
"$HOME/opt/mpi-rocm/bin/mpiexec" --mca pml ucx -np 1 ~/dev/catalyst-gpu/STREAmS-2/code/streams_2.exe
