# Run inside the 3D Slicer Python console. / 請在 3D Slicer Python 主控台執行。
exec("""
import slicer
pet_candidates = [v for v in slicer.util.getNodesByClass("vtkMRMLScalarVolumeNode")
                  if "QIN-HEADNECK-01-0139" in v.GetName() and v.GetImageData() is not None]
if len(pet_candidates) != 1 or pet_candidates[0].GetParentTransformNode() is not None:
    raise RuntimeError("Load one untransformed QIN0139 volume with its original geometry first.")
slicer.modules.markups.logic().JumpSlicesToLocation(
    41.3, 220.1, -980.2, True)
pet_cross = slicer.mrmlScene.GetFirstNodeByClass(
    "vtkMRMLCrosshairNode")
if pet_cross:
    pet_cross.SetCrosshairMode(1)
    pet_cross.SetCrosshairRAS(41.3, 220.1, -980.2)
print("Views positioned; no segmentation was created.")
""")
