# script-version: 2.0
# Catalyst state generated using paraview version 6.1.0-RC1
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
    ViewSize=[893, 811],
    InteractionMode='2D',
    CenterOfRotation=[1.132425308227539, 0.0, 0.0],
    CameraPosition=[0.8137864730126683, -0.05541550530214461, 153.58673685870002],
    CameraFocalPoint=[0.8137864730126683, -0.05541550530214461, 0.0],
)

# ----------------------------------------------------------------
# setup the data processing pipelines
# ----------------------------------------------------------------

# create a new 'XML Partitioned Dataset Reader'
grid = XMLPartitionedDatasetReader(registrationName="grid")
# grid = TrivialProducer(registrationName="grid")

# ----------------------------------------------------------------
# setup the visualization in view 'renderView1'
# ----------------------------------------------------------------

# show data from grid
gridDisplay = Show(grid, renderView1, 'StructuredGridRepresentation')

# get color transfer function/color map for 'u'
uLUT = GetColorTransferFunction('u')
uLUT.Set(
    RGBPoints=GenerateRGBPoints(
        preset_name='Blue - Green - Orange',
        range_min=-0.07006246505593176,
        range_max=1.195641899967078,
    ),
    ColorSpace='RGB',
    NanColor=[0.25, 0.0, 0.0],
    ScalarRangeInitialized=1.0,
)

# trace defaults for the display properties.
gridDisplay.Set(
    Representation='Surface',
    ColorArrayName=['POINTS', 'u'],
    LookupTable=uLUT,
    Assembly='Hierarchy',
)

# init the 'Piecewise Function' selected for 'ScaleTransferFunction'
gridDisplay.ScaleTransferFunction.Points = [0.6586521100636165, 0.0, 0.5, 0.0, 1.606174609779895, 1.0, 0.5, 0.0]

# init the 'Piecewise Function' selected for 'OpacityTransferFunction'
gridDisplay.OpacityTransferFunction.Points = [0.6586521100636165, 0.0, 0.5, 0.0, 1.606174609779895, 1.0, 0.5, 0.0]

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
gridDisplay.SetScalarBarVisibility(renderView1, True)

# ----------------------------------------------------------------
# setup color maps and opacity maps used in the visualization
# note: the Get..() functions create a new object, if needed
# ----------------------------------------------------------------

# get opacity transfer function/opacity map for 'u'
uPWF = GetOpacityTransferFunction('u')
uPWF.Set(
    Points=[-0.07006246505593176, 0.0, 0.5, 0.0, 1.195641899967078, 1.0, 0.5, 0.0],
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
    ImageResolution=[893, 811],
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
