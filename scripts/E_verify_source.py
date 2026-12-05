# Run inside the 3D Slicer Python console. / 請在 3D Slicer Python 主控台執行。
exec("""
import slicer
pet_candidates = [
    v for v in slicer.util.getNodesByClass("vtkMRMLScalarVolumeNode")
    if "QIN-HEADNECK-01-0139" in v.GetName()
    and v.GetImageData() is not None]
if len(pet_candidates) != 1:
    raise RuntimeError("Expected one QIN0139 volume. Check Step 5.")
pet_vol = pet_candidates[0]
pet_quantity = pet_vol.GetVoxelValueQuantity()
pet_units = pet_vol.GetVoxelValueUnits()
print("Volume:", pet_vol.GetName())
print("Quantity:",
      pet_quantity.GetCodeMeaning() if pet_quantity else "MISSING")
print("Units:", pet_units.GetCodeValue() if pet_units else "MISSING")
""")
