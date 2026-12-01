#----------------------------------------------------------------------
# SUPPORTED COMPILE: nv-cuda, nv, intel, gnu, ibmxl, cray-cuda
# SUPPORTED MODES  : opt, debug [default=debug]
# SUPPORTED PRECISIONS (PREC) : single, double [default=double]
#----------------------------------------------------------------------
EQUATION = "singleideal"
BACKEND  = "amd"
COMPILE  = "hip"
MODE     = "opt"
PREC     = "double"
CUDA_VER =
MPI_CMD  = 
CGAL = "no"
CATALYST = "v2"

define LOAD
This is the standard Linux makefile. Please make sure gfortran, gcc and mpif90 commands are available.
endef
export LOAD

HIP_PLATFORM=amd

#HIPFC = /home/sciviz/dev/catalyst-gpu/hipfort/build/install/bin/hipfc
HIPFC = ~/opt/mpi-rocm/bin/mpif90
HIPCC = hipcc -fPIC --offload-arch=gfx1201
INCLUDE   = -I/home/sciviz/dev/catalyst-gpu/hipfort/build/install/include/hipfort/amdgcn/
FCLIBS    = -L/home/sciviz/dev/catalyst-gpu/hipfort/build/install/lib/ -lhipfort-amdgcn -L/opt/rocm/lib -lamdhip64 -Wl,-rpath,/opt/rocm/lib -lstdc++

CATALYST_INCLUDE = -I/home/sciviz/dev/catalyst-gpu/catalyst/install/include/catalyst-2.1 -I/home/sciviz/dev/catalyst-gpu/catalyst/install/include/catalyst-2.1/conduit
CATALYST_LDFLAGS = -Wl,-rpath,/home/sciviz/dev/catalyst-gpu/catalyst/install/lib /home/sciviz/dev/catalyst-gpu/catalyst/install/lib/libcatalyst.so /home/sciviz/dev/catalyst-gpu/catalyst/install/lib/libcatalyst_fortran.so -Wl,-rpath,/home/sciviz/dev/catalyst-gpu/catalyst/install/lib/catalyst

