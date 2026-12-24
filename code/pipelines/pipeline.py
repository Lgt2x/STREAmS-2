# script-version: 2.0
import os
import socket

import paraview
paraview.compatibility.major = 6
paraview.compatibility.minor = 2
from vtkmodules.vtkParallelCore import vtkCommunicator, vtkMultiProcessController

from paraview.simple import *
paraview.simple._DisableFirstRenderCameraReset()

def print0(*args, **kwargs):
    controller = vtkMultiProcessController.GetGlobalController()
    if controller.GetLocalProcessId() == 0:
        print(*args, **kwargs)

host = socket.gethostname()
if socket.gethostname().startswith("g") and socket.gethostname()[1:].isdigit(): # HPC
    host = "hpc"
print0(f"Running on {host}")

ISOVALUE = 1.0
# Hardcoded plugin paths for each used host
if host == "Megara":
    LoadPlugin('/home/sciviz/dev/catalyst-gpu/paraview/build/lib/paraview-6.2/plugins/VTKmFilters/VTKmFilters.so', remote=False, ns=globals())
elif host == "hpc":
    LoadPlugin('/lus/home/CT6/cad17326/fmazen/cgpu/paraview/build/lib64/paraview-6.2/plugins/VTKmFilters/VTKmFilters.so', remote=False, ns=globals())
    ISOVALUE = 1.5 # More Z cells, more clutter in the turbulences
elif os.getenv("PV_VISKORES"):
    raise Exception("Unknown host")


config_name = f"{os.getenv("PV_PIPELINE")}_{os.getenv("PV_RENDERING")}{"_Viskores" if os.getenv("PV_VISKORES") == "1" else ""}"
def catalyst_initialize():
    from vtkmodules.vtkAcceleratorsVTKmCore import vtkmDeviceSelection
    print0(f"Viskores available devices: {vtkmDeviceSelection.GetAvailableDevices()}")
    print0(f"Config: {config_name}")
    assert vtkmDeviceSelection.ForceDevice("Kokkos")


view_size=(3840, 2160)

if os.getenv("PV_RENDERING") == "ANARI":
    view = CreateView('AnariRenderView')
else:
    view = CreateView('RenderView')


spp = '200' # High quality render
if os.getenv("PV_BENCH"):
    spp = '20'

view.Set(
    ViewSize=view_size,
    CenterOfRotation=[22.711137728765607, 6.401265621185303, 0.8250000178813934],
    CameraPosition=[26.798473920201616, 2.636633700991591, 7.666332965437178],
    CameraFocalPoint=[28.174157464539512, 1.7492292834125298, 4.485114137410229],
    CameraViewUp=[0.2092732892351265, 0.9615694052958461, -0.17773285912206532],
    ANARIRendererParameters=['ambientRadiance', '1', '1', 'crosshairs', '0', 'false', 'denoise', '0', 'true', 'fadeOutDenoiser', '0', 'true', 'pixelSamples', '1', spp, 'upscale', '0', 'true'],
    ANARILibrary=["environment"]
)

if os.getenv("PV_RENDERING") == "Ospray":
    materialLibrary1 = GetMaterialLibrary()
    view.Set(
        EnableRayTracing=1,
        BackEnd='OSPRay pathtracer',
        SamplesPerPixel=int(spp),
        OSPRayMaterialLibrary=materialLibrary1,
    )


# Catalyst source
grid = XMLPartitionedDatasetReader(registrationName='grid', FileName=['/home/sciviz/dev/catalyst-gpu/STREAmS-2/code/datasets_iter_1k_dt_1e-2/grid_000001.vtpd'])
grid.PointArrayStatus = ['u', 'v', 'w', 'swirling_strength']

if os.getenv("PV_PIPELINE") == "Surface":
    contour_display = Show(grid, view, 'StructuredGridRepresentation')

    wLUT = GetColorTransferFunction('w')
    wLUT.Set(
        RGBPoints=GenerateRGBPoints(
            range_min=-0.2920464850311993,
            range_max=0.29567244068295523,
        ),
        ScalarRangeInitialized=1.0,
    )
    contour_display.Set(
        Representation='Surface',
        ColorArrayName=['POINTS', 'w'],
        LookupTable=wLUT,
        Assembly='Hierarchy',
    )

    contour_display.ScaleTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 93.09821806335833, 1.0, 0.5, 0.0]
    contour_display.OpacityTransferFunction.Points = [0.0, 0.0, 0.5, 0.0, 93.09821806335833, 1.0, 0.5, 0.0]

    wLUTColorBar = GetScalarBar(wLUT, view)
    wLUTColorBar.Set(
        Title='w',
        ComponentTitle='',
    )

    wLUTColorBar.Visibility = 1
    contour_display.SetScalarBarVisibility(view, True)


    wPWF = GetOpacityTransferFunction('w')
    wPWF.Set(
        Points=[-0.2920464850311993, 0.0, 0.5, 0.0, 0.29567244068295523, 1.0, 0.5, 0.0],
        ScalarRangeInitialized=1,
    )
elif os.getenv("PV_PIPELINE") == "Contour":
    mergeVectorComponents1 = MergeVectorComponents(registrationName='MergeVectorComponents1', Input=grid)
    mergeVectorComponents1.Set(
        XArray='u',
        YArray='v',
        ZArray='w',
        OutputVectorName='velocity',
    )

    if os.getenv("PV_VISKORES") == "1":
        gradient = VTKmGradient(registrationName='VTKmGradient1', Input=mergeVectorComponents1)
        gradient.Set(
            ScalarArray=['POINTS', 'velocity'],
            ComputeGradient=0,
            ComputeQCriterion=1,
        )
        contour = VTKmContour(registrationName='VTKmContour1', Input=gradient)
        contour.Set(
            ContourBy=['POINTS', 'Q-criterion'],
            Isosurfaces=[ISOVALUE],
        )
    else:
        gradient = Gradient(registrationName='Gradient1', Input=mergeVectorComponents1)
        gradient.Set(
            ScalarArray=['POINTS', 'velocity'],
            ComputeQCriterion=1,
        )

        contour = Contour(registrationName='Contour1', Input=gradient)
        contour.Set(
            ContourBy=['POINTS', 'Q Criterion'],
            Isosurfaces=[ISOVALUE],
        )

    contour_display = Show(contour, view, 'GeometryRepresentation')
    velocityLUT = GetColorTransferFunction('velocity')
    velocityLUT.Set(
        RGBPoints=GenerateRGBPoints(
            range_min=0.0,
            range_max=3.5539329071004873,
        ),
        ScalarRangeInitialized=1.0,
    )
    contour_display.Set(
        Representation='Surface',
        ColorArrayName=['POINTS', 'velocity'],
        LookupTable=velocityLUT,
        SelectNormalArray='Normals',
    )
    contour_display.ScaleTransferFunction.Points = [-4.450210094451904, 0.0, 0.5, 0.0, -4.449233531951904, 1.0, 0.5, 0.0]
    contour_display.OpacityTransferFunction.Points = [-4.450210094451904, 0.0, 0.5, 0.0, -4.449233531951904, 1.0, 0.5, 0.0]
    velocityLUTColorBar = GetScalarBar(velocityLUT, view)
    velocityLUTColorBar.Set(
        Title='velocity',
        ComponentTitle='Magnitude',
    )

    outline_display = Show(grid, view, 'StructuredGridRepresentation')
    outline_display.Set(
        Representation='Outline',
        ColorArrayName=[None, ''],
        LineWidth=0.1,
    )
elif os.getenv("PV_PIPELINE") == "Volume":
    pass


if os.getenv("PV_FILE_EXPORT"):
    vtpd = CreateExtractor('VTPD', grid, registrationName='VTPD')
    vtpd.Writer.FileName = "grid_{timestep:04d}.vtpd"

pNG1 = CreateExtractor('PNG', view, registrationName='PNG1')
pNG1.Writer.Set(
    FileName='Render_{timestep:06d}.png',
    ImageResolution=view_size,
    Format='PNG',
)

# Catalyst options
from paraview import catalyst
options = catalyst.Options()
options.GlobalTrigger = 'TimeStep'
options.GlobalTrigger.Frequency = 1
if host == "hpc":
    options.ExtractsOutputDirectory = f"{os.getenv('WORKDIR')}/stream_extracts/{config_name}"
else:
    options.ExtractsOutputDirectory = f"extracts/{config_name}"

def catalyst_execute(info):
    global grid
    grid.UpdatePipeline()
    print0("-----------------------------------")
    print0("Catalyst executing (cycle={}, time={})".format(info.cycle, info.time))
    print0(f"bounds: {grid.GetDataInformation().GetBounds()}")
    print0(f"points: {grid.GetDataInformation().GetNumberOfPoints()}")
    print0(f"cells: {grid.GetDataInformation().GetNumberOfCells()}")

# ------------------------------------------------------------------------------
if __name__ == '__main__':
    from paraview.simple import SaveExtractsUsingCatalystOptions
    # Code for non in-situ environments; if executing in post-processing
    # i.e. non-Catalyst mode, let's generate extracts using Catalyst options
    SaveExtractsUsingCatalystOptions(options)
