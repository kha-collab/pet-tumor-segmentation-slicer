# Run inside the 3D Slicer Python console. / 請在 3D Slicer Python 主控台執行。
exec("""
import slicer, SegmentStatistics
pet_editor = slicer.modules.segmenteditor.widgetRepresentation()
pet_editor = pet_editor.self().editor
pet_seg = pet_editor.segmentationNode()
pet_vol = pet_editor.sourceVolumeNode()
if pet_seg is None or pet_vol is None:
    raise RuntimeError("Select the segmentation and SUVbw source.")
if pet_seg.GetSegmentation().GetNumberOfSegments() == 0:
    raise RuntimeError("The segmentation contains no segments.")
pet_units = pet_vol.GetVoxelValueUnits()
if pet_units is None or pet_units.GetCodeValue() != "{SUVbw}g/ml":
    raise RuntimeError("The source is not labelled SUVbw. Verify the import before measuring.")
if pet_vol.GetParentTransformNode() is not None or pet_seg.GetParentTransformNode() is not None:
    raise RuntimeError("This helper expects untransformed PET and segmentation nodes.")
pet_stats = SegmentStatistics.SegmentStatisticsLogic()
pet_par = pet_stats.getParameterNode()
pet_par.SetParameter("Segmentation", pet_seg.GetID())
pet_par.SetParameter("ScalarVolume", pet_vol.GetID())
pet_par.SetParameter("visibleSegmentsOnly", "False")
for pet_plugin, pet_on in [
    ("ScalarVolume", "True"),
    ("Labelmap", "False"),
    ("ClosedSurface", "False")]:
    pet_par.SetParameter(
        pet_plugin + "SegmentStatisticsPlugin.enabled", pet_on)
pet_stats.computeStatistics()
pet_table = slicer.mrmlScene.GetFirstNodeByName("Recorded_Statistics")
if pet_table is None:
    pet_table = slicer.mrmlScene.AddNewNodeByClass(
        "vtkMRMLTableNode", "Recorded_Statistics")
if not pet_table.IsA("vtkMRMLTableNode"):
    raise RuntimeError("Recorded_Statistics is not a table node.")
pet_stats.exportToTable(pet_table)
pet_stats.showTable(pet_table)
print("Statistics ready; run Appendix D to save.")
""")
