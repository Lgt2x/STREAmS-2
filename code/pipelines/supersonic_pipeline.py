# script-version: 2.0
# Catalyst state generated using paraview version 6.1.0
import paraview
paraview.compatibility.major = 6
paraview.compatibility.minor = 1

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# ----------------------------------------------------------------
# setup views used in the visualization
# ----------------------------------------------------------------

# Create a new 'Render View'
renderView1 = CreateView('RenderView')
renderView1.Set(
    ViewSize=[1560, 779],
    CenterOfRotation=[49.99999978579581, 5.953140473808162, 2.4874999998137355],
    CameraPosition=[3.361072564468002, 7.793824415739155, 19.214553913145103],
    CameraFocalPoint=[28.346955227109934, -3.0102623709690723, -13.318092018375154],
    CameraViewUp=[0.06844151213220598, 0.9613468404565861, -0.2666983535029722],
)

LoadPlugin('/home/sciviz/dev/catalyst-gpu/paraview/build/lib/paraview-5.11/plugins/VTKmFilters/VTKmFilters.so', remote=False, ns=globals())

# ----------------------------------------------------------------
# setup the data processing pipelines
# ----------------------------------------------------------------

# create a new 'XML Partitioned Dataset Reader'
grid = XMLPartitionedDatasetReader(registrationName='grid')

resampleToImage1 = ResampleToImage(registrationName='ResampleToImage1', Input=grid)
resampleToImage1.SamplingDimensions = [1536, 110, 100]

# create a new 'VTKm Clip'
vTKmClip1 = VTKmClip(registrationName='VTKmClip1', Input=resampleToImage1)
vTKmClip1.Set(
    Scalars=['POINTS', 'u'],
    ClipValue=0.8097587460603491,
)

# create a new 'VTKm Contour'
vTKmContour1 = VTKmContour(registrationName='VTKmContour1', Input=vTKmClip1)
vTKmContour1.Set(
    ContourBy=['POINTS', 'u'],
    Isosurfaces=[1.6875163583322852],
)

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# find source
vTKmClip1_1 = FindSource('VTKmClip1')

# show data from vTKmClip1_1
vTKmClip1_1Display = Show(OutputPort(vTKmClip1_1, 1), renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
vTKmClip1_1Display.Set(
    Representation='Surface',
    ColorArrayName=[None, ''],
    Assembly='Hierarchy',
)

# show data from vTKmContour1
vTKmContour1Display = Show(vTKmContour1, renderView1, 'GeometryRepresentation')

# get color transfer function/color map for 'density'
densityLUT = GetColorTransferFunction('density')
densityLUT.Set(
    RGBPoints=GenerateRGBPoints(
        range_min=0.670786854135664,
        range_max=0.879118485792645,
    ),
    ScalarRangeInitialized=1.0,
)

# trace defaults for the display properties.
vTKmContour1Display.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', 'density'],
    LookupTable=densityLUT,
    SelectNormalArray='Normals',
    Assembly='Hierarchy',
)

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
vTKmContour1Display.ScaleTransferFunction.Points = [-0.9999932646751404, 0.0, 0.5, 0.0, 0.9999952912330627, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
vTKmContour1Display.OpacityTransferFunction.Points = [-0.9999932646751404, 0.0, 0.5, 0.0, 0.9999952912330627, 1.0, 0.5, 0.0]

# setup the color legend parameters for each legend in this view

# get color legend/bar for densityLUT in view renderView1
densityLUTColorBar = GetScalarBar(densityLUT, renderView1)
densityLUTColorBar.Set(
    Title='density',
    ComponentTitle='',
)

# set color bar visibility
densityLUTColorBar.Visibility = 1

# show color legend
vTKmContour1Display.SetScalarBarVisibility(renderView1, True)

# ----------------------------------------------------------------
# setup color maps and opacity maps used in the visualization
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get opacity transfer function/opacity map for 'density'
densityPWF = GetOpacityTransferFunction('density')
densityPWF.Set(
    Points=[0.670786854135664, 0.0, 0.5, 0.0, 0.879118485792645, 1.0, 0.5, 0.0],
    ScalarRangeInitialized=1,
)

# ----------------------------------------------------------------
# setup extractors
# ----------------------------------------------------------------

# create extractor
pNG1 = CreateExtractor('PNG', renderView1, registrationName='PNG1')
# trace defaults for the extractor.
# init the 'PNG' selected for 'Writer'
pNG1.Writer.Set(
    FileName='RenderView1_{timestep:06d}{camera}.png',
    ImageResolution=[1560, 779],
    Format='PNG',
)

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
