# script-version: 2.0
# Catalyst state generated using paraview version 6.1.1-604-gea0532411b
import paraview
paraview.compatibility.major = 6
paraview.compatibility.minor = 1

# import os
# from vtkmodules.vtkCommonCore import vtkLogger

# rank = os.environ.get("OMPI_COMM_WORLD_RANK", "0")
# vtkLogger.SetStderrVerbosity(vtkLogger.VERBOSITY_TRACE)
# vtkLogger.LogToFile(
#     f"/tmp/catalyst-rank-{rank}.log",
#     vtkLogger.APPEND,
#     vtkLogger.VERBOSITY_TRACE,
# )

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

LoadPlugin('/home/sciviz/dev/catalyst-gpu/paraview/build/lib/paraview-6.2/plugins/VTKmFilters/VTKmFilters.so', remote=False, ns=globals())

# ----------------------------------------------------------------
# setup views used in the visualization
# ----------------------------------------------------------------

# Create a new 'Render View'
renderView1 = CreateView('RenderView')
renderView1.Set(
    ViewSize=[1430, 764],
    CenterOfRotation=[22.711137728765607, 6.401265621185303, 0.9900000244379044],
    UseLight=0,
    CameraPosition=[17.529220002960436, 4.823964458437474, 18.04566259071908],
    CameraFocalPoint=[27.199490008891683, 2.607261808270345, 4.945069597591487],
    CameraViewUp=[0.10982450434389564, 0.9901819144796049, -0.08647747962979765],
)

# ----------------------------------------------------------------
# setup the data processing pipelines
# ----------------------------------------------------------------

# create a new 'XML Partitioned Dataset Reader'
grid = XMLPartitionedDatasetReader(registrationName='grid')
grid.PointArrayStatus = ['u', 'v', 'w']

# create a new 'Merge Vector Components'
mergeVectorComponents1 = MergeVectorComponents(registrationName='MergeVectorComponents1', Input=grid)
mergeVectorComponents1.Set(
    XArray='u',
    YArray='v',
    ZArray='w',
)

# create a new 'VTKm Gradient'
vTKmGradient1 = VTKmGradient(registrationName='VTKmGradient1', Input=mergeVectorComponents1)
vTKmGradient1.Set(
    ScalarArray=['POINTS', 'Vector'],
    ComputeGradient=0,
    ComputeQCriterion=1,
)

# create a new 'VTKm Contour'
vTKmContour1 = VTKmContour(registrationName='VTKmContour1', Input=vTKmGradient1)
vTKmContour1.Set(
    ContourBy=['POINTS', 'Q-criterion'],
    Isosurfaces=[0.55],
)

# ----------------------------------------------------------------
# setup extractors
# ----------------------------------------------------------------

# create extractor
vTKHDF1 = CreateExtractor('VTKHDF', grid, registrationName='VTKHDF1')
# trace defaults for the extractor.
# init the 'VTKHDF' selected for 'Writer'
vTKHDF1.Writer.Input = vTKmContour1

# ----------------------------------------------------------------
# setup camera links
# ----------------------------------------------------------------

# ------------------------------------------------------------------------------
# Catalyst options
from paraview import catalyst
options = catalyst.Options()

# ------------------------------------------------------------------------------
if __name__ == '__main__':
    from paraview.simple import SaveExtractsUsingCatalystOptions
    # Code for non in-situ environments; if executing in post-processing
    # i.e. non-Catalyst mode, let's generate extracts using Catalyst options
    SaveExtractsUsingCatalystOptions(options)

def catalyst_execute(info):
    global grid
    grid.UpdatePipeline()
    print("-----------------------------------")
    print("executing (cycle={}, time={})".format(info.cycle, info.time))
    print("bounds:", grid.GetDataInformation().GetBounds())
    print("cells:", grid.GetDataInformation().GetNumberOfCells())
    print("points:", grid.GetDataInformation().GetNumberOfPoints())
