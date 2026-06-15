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

#HIPFC = /home/sciviz/dev/abdessamed/hipfort/install/bin/hipfc
#HIPFC = /home/sciviz/dev/abdessamed/ompi/install/bin/mpif90
HIPFC = mpif90
HIPCC = hipcc -fPIC --offload-arch=gfx1201 --offload-arch=gfx1036
INCLUDE   = -I/home/sciviz/dev/abdessamed/hipfort/install/include/hipfort/amdgcn/
FCLIBS    = -L/home/sciviz/dev/abdessamed/hipfort/install/lib/ -lhipfort-amdgcn -L/opt/rocm-7.2.1/lib -lamdhip64 -Wl,-rpath,/opt/rocm-7.2.1/lib -lstdc++

CATALYST_INCLUDE = -I/home/sciviz/dev/abdessamed/catalyst/install/include/catalyst-2.1 -I/home/sciviz/dev/abdessamed/catalyst/install/include/catalyst-2.1/conduit
CATALYST_LDFLAGS = -Wl,-rpath,/home/sciviz/dev/abdessamed/catalyst/install/lib /home/sciviz/dev/abdessamed/catalyst/install/lib/libcatalyst.so.3 /home/sciviz/dev/abdessamed/catalyst/install/lib/libcatalyst_fortran.so -Wl,-rpath,/home/sciviz/dev/abdessamed/catalyst/install/lib/catalyst

