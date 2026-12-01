# script-version: 2.0
# Catalyst state generated using paraview version 6.1.1-604-gea0532411b
import paraview
paraview.compatibility.major = 6
paraview.compatibility.minor = 1

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

LoadPlugin('/home/sciviz/dev/catalyst-gpu/paraview/build/lib/paraview-5.11/plugins/VTKmFilters/VTKmFilters.so', remote=False, ns=globals())

# ----------------------------------------------------------------
# setup views used in the visualization
# ----------------------------------------------------------------

# Create a new 'Render View'
renderView1 = CreateView('RenderView')
renderView1.Set(
    ViewSize=[1430, 764],
    CenterOfRotation=[22.711137728765607, 6.401265621185303, 0.9900000244379044],
    UseLight=0,
    CameraPosition=[4.920328958849879, 3.4835999407404317, -8.140751790938635],
    CameraFocalPoint=[23.09079885015284, 2.977762877512618, -0.08076551446261566],
    CameraViewUp=[0.03014662951975641, 0.9995317884195819, -0.005233036150333781],
)

# ----------------------------------------------------------------
# setup the data processing pipelines
# ----------------------------------------------------------------

# create a new 'XML Partitioned Dataset Reader'
grid = XMLPartitionedDatasetReader(registrationName='grid')
grid.PointArrayStatus = ['u', 'v', 'w', 'swirling_strength']

# create a new 'VTKm Contour'
vTKmContour1 = VTKmContour(registrationName='VTKmContour1', Input=grid)
vTKmContour1.Set(
    ContourBy=['POINTS', 'u'],
    Isosurfaces=[1.0],
)

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from vTKmContour1
vTKmContour1Display = Show(vTKmContour1, renderView1, 'GeometryRepresentation')

# get color transfer function/color map for 'v'
vLUT = GetColorTransferFunction('v')
vLUT.Set(
    RGBPoints=GenerateRGBPoints(
        range_min=-0.709125213700574,
        range_max=1.0241932872598647,
    ),
    ScalarRangeInitialized=1.0,
)

# trace defaults for the display properties.
vTKmContour1Display.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', 'v'],
    LookupTable=vLUT,
    SelectNormalArray='Normals',
    Assembly='Hierarchy',
)

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
vTKmContour1Display.ScaleTransferFunction.Points = [-0.9991704011203996, 0.0, 0.5, 0.0, 0.9998486106028998, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
vTKmContour1Display.OpacityTransferFunction.Points = [-0.9991704011203996, 0.0, 0.5, 0.0, 0.9998486106028998, 1.0, 0.5, 0.0]

# setup the color legend parameters for each legend in this view

# get color legend/bar for vLUT in view renderView1
vLUTColorBar = GetScalarBar(vLUT, renderView1)
vLUTColorBar.Set(
    Title='v',
    ComponentTitle='',
)

# set color bar visibility
vLUTColorBar.Visibility = 1

# show color legend
vTKmContour1Display.SetScalarBarVisibility(renderView1, True)

# ----------------------------------------------------------------
# setup color maps and opacity maps used in the visualization
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get opacity transfer function/opacity map for 'v'
vPWF = GetOpacityTransferFunction('v')
vPWF.Set(
    Points=[-0.709125213700574, 0.0, 0.5, 0.0, 1.0241932872598647, 1.0, 0.5, 0.0],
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
    ImageResolution=[3840, 2160],
    Format='PNG',
)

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
