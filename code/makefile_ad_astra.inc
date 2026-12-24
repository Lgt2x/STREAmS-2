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
HIPFC = ftn -ffree-line-length-none
HIPCC = hipcc -fPIC --offload-arch=gfx90a
INCLUDE   = -I/opt/cray/pe/mpich/9.0.1/ofi/gnu/11.2/include -I/lus/home/CT6/cad17326/fmazen/cgpu/hipfort/build/install/include/fortran/f95/hipfort/amdgcn/
FCLIBS    = -L/opt/cray/pe/mpich/9.0.1/ofi/gnu/11.2/lib -lmpi -L/opt/cray/pe/mpich/9.0.1/gtl/lib -lmpi_gtl_hsa -Wl,--copy-dt-needed-entries -L/lus/home/CT6/cad17326/fmazen/cgpu/hipfort/build/install/lib/fortran/f95 -lhipfort-amdgcn -L/opt/rocm-6.4.3/lib -lamdhip64 -Wl,-rpath,/opt/rocm-6.4.3/lib -lstdc++

CATALYST_INCLUDE = -I/lus/home/CT6/cad17326/fmazen/cgpu/catalyst/build/install/include/catalyst-2.1 -I/lus/home/CT6/cad17326/fmazen/cgpu/catalyst/build/install/include/catalyst-2.1/conduit
CATALYST_LDFLAGS = -Wl,-rpath,/lus/home/CT6/cad17326/fmazen/cgpu/catalyst/build/install/lib64 /lus/home/CT6/cad17326/fmazen/cgpu/catalyst/build/install/lib64/libcatalyst.so.3 /lus/home/CT6/cad17326/fmazen/cgpu/catalyst/build/install/lib64/libcatalyst_fortran.so -Wl,-rpath,/lus/home/CT6/cad17326/fmazen/cgpu/catalyst/build/install/lib64/catalyst/
