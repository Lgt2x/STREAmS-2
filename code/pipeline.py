# script-version: 2.0
# Catalyst state generated using paraview version 6.1.1-604-gea0532411b
import paraview
paraview.compatibility.major = 6
paraview.compatibility.minor = 1

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

LoadPlugin('/home/sciviz/dev/abdessamed/paraview/build/lib/paraview-6.1/plugins/VTKmFilters/VTKmFilters.so', remote=False, ns=globals())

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
grid.PointArrayStatus = ['u', 'v', 'w', 'swirling_strength']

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
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from vTKmContour1
vTKmContour1Display = Show(vTKmContour1, renderView1, 'GeometryRepresentation')

# get color transfer function/color map for 'u'
uLUT = GetColorTransferFunction('u')
uLUT.Set(
    RGBPoints=GenerateRGBPoints(
        range_min=-2.7142623109781905,
        range_max=3.7823079130820396,
    ),
    ScalarRangeInitialized=1.0,
)

# trace defaults for the display properties.
vTKmContour1Display.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', 'u'],
    LookupTable=uLUT,
    SelectNormalArray='Normals',
    Assembly='Hierarchy',
)

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
vTKmContour1Display.ScaleTransferFunction.Points = [-133.58754108740038, 0.0, 0.5, 0.0, 47.50490854468916, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
vTKmContour1Display.OpacityTransferFunction.Points = [-133.58754108740038, 0.0, 0.5, 0.0, 47.50490854468916, 1.0, 0.5, 0.0]

# setup the color legend parameters for each legend in this view

# get color legend/bar for uLUT in view renderView1
uLUTColorBar = GetScalarBar(uLUT, renderView1)
uLUTColorBar.Set(
    Title='u',
    ComponentTitle='',
)

# set color bar visibility
uLUTColorBar.Visibility = 1

# show color legend
vTKmContour1Display.SetScalarBarVisibility(renderView1, True)

# ----------------------------------------------------------------
# setup color maps and opacity maps used in the visualization
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get opacity transfer function/opacity map for 'u'
uPWF = GetOpacityTransferFunction('u')
uPWF.Set(
    Points=[-2.7142623109781905, 0.0, 0.5, 0.0, 3.7823079130820396, 1.0, 0.5, 0.0],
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
