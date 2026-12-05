# Run inside the 3D Slicer Python console. / 請在 3D Slicer Python 主控台執行。
exec("""
import slicer
import numpy as np
from scipy import ndimage
pet_editor = slicer.modules.segmenteditor.widgetRepresentation()
pet_editor = pet_editor.self().editor
pet_seg = pet_editor.segmentationNode()
pet_vol = pet_editor.sourceVolumeNode()
pet_id = pet_editor.currentSegmentID()
if pet_seg is None or pet_vol is None or not pet_id:
    raise RuntimeError("Select a segment and SUVbw source first.")
pet_units = pet_vol.GetVoxelValueUnits()
if pet_units is None or pet_units.GetCodeValue() != "{SUVbw}g/ml":
    raise RuntimeError("The source is not labelled SUVbw. Verify the import before measuring.")
if pet_vol.GetParentTransformNode() is not None or pet_seg.GetParentTransformNode() is not None:
    raise RuntimeError("This helper expects untransformed PET and segmentation nodes.")
pet_mask = slicer.util.arrayFromSegmentBinaryLabelmap(
    pet_seg, pet_id, pet_vol).astype(bool)
if not pet_mask.any():
    raise RuntimeError("The selected segment is empty.")
pet_data = slicer.util.arrayFromVolume(pet_vol)
pet_values = pet_data[pet_mask].astype(float)
if not np.isfinite(pet_values).all():
    raise RuntimeError("Non-finite PET values found.")
_, pet_regions = ndimage.label(pet_mask)
pet_voxels = int(pet_mask.sum())
pet_ml = pet_voxels * np.prod(pet_vol.GetSpacing()) / 1000
print("Connected regions (6-neighbour):", pet_regions)
print("Voxels:", pet_voxels)
print("Volume (mL):", round(float(pet_ml), 3))
print("SUVbw mean:", round(float(pet_values.mean()), 3))
print("SUVbw max:", round(float(pet_values.max()), 3))
""")
