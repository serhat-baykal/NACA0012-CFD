from paraview.simple import *
import os

_DisableFirstRenderCameraReset = None

case = OpenFOAMReader(
    FileName=os.path.abspath("NACA0012.foam")
)
case.MeshRegions = ["internalMesh"]
case.CellArrays = ["U", "p"]

scene = GetAnimationScene()
scene.UpdateAnimationUsingDataTimeSteps()
scene.GoToLast()

section = Slice(Input=case)
section.SliceType = "Plane"
section.SliceType.Origin = [0.5, -0.5, 0]
section.SliceType.Normal = [0, 1, 0]

view = GetActiveViewOrCreate("RenderView")
view.ViewSize = [1920, 1080]

display = Show(section, view)
display.Representation = "Surface"

ColorBy(display, ("POINTS", "U", "Magnitude"))
display.RescaleTransferFunctionToDataRange(True, False)
display.SetScalarBarVisibility(view, True)

view.UseColorPaletteForBackground = 0
view.Background = [0.04, 0.04, 0.04]

Render(view)
view.CameraPosition = [0.7, -10, 0]
view.CameraFocalPoint = [0.7, -0.5, 0]
view.CameraViewUp = [0, 0, 1]
view.CameraParallelProjection = 1
view.CameraParallelScale = 0.65

Render(view)

SaveScreenshot(
    "results/velocity.png",
    view,
    ImageResolution=[1920, 1080]
)

display.SetScalarBarVisibility(view, False)
ColorBy(display, ("POINTS", "p"))
GetScalarBar(GetColorTransferFunction("U"), view).Visibility = 0
display.HideScalarBarIfNotNeeded(GetColorTransferFunction("U"), view)
display.SetScalarBarVisibility(view, True)
display.RescaleTransferFunctionToDataRange(True, False)
Render(view)

SaveScreenshot(
    "results/pressure.png",
    view,
    ImageResolution=[1920, 1080]
)

print("Images saved successfully.")
SaveState("NACA0012.pvsm")
