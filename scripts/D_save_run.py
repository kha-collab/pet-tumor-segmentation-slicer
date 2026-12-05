# Run inside the 3D Slicer Python console after C. / 在 Slicer 內執行 C 後使用。
exec("""
import os, qt, slicer

def pet_save_run():
    if "pet_stats" not in globals() or "pet_table" not in globals():
        raise RuntimeError("Run Appendix C in this Slicer session first.")
    if slicer.mrmlScene.GetNodeByID(pet_table.GetID()) is not pet_table:
        raise RuntimeError("The statistics table is no longer in this scene. Run C again.")
    current_editor = slicer.modules.segmenteditor.widgetRepresentation().self().editor
    current_seg = current_editor.segmentationNode()
    current_vol = current_editor.sourceVolumeNode()
    parameters = pet_stats.getParameterNode()
    if (current_seg is None or current_vol is None
            or parameters.GetParameter("Segmentation") != current_seg.GetID()
            or parameters.GetParameter("ScalarVolume") != current_vol.GetID()):
        raise RuntimeError("The selected inputs changed. Run C with the intended inputs again.")
    current_units = current_vol.GetVoxelValueUnits()
    if current_units is None or current_units.GetCodeValue() != "{SUVbw}g/ml":
        raise RuntimeError("Verify the SUVbw source before export.")
    if current_seg.GetParentTransformNode() is not None or current_vol.GetParentTransformNode() is not None:
        raise RuntimeError("This helper expects untransformed PET and segmentation nodes.")
    if current_seg.GetSegmentation().GetNumberOfSegments() == 0:
        raise RuntimeError("There are no segments to export.")
    pet_folder = qt.QFileDialog.getExistingDirectory(
        slicer.util.mainWindow(), "Choose the exact output folder",
        os.path.expanduser("~/Documents"))
    if not pet_folder:
        print("Cancelled; no files saved.")
        return
    pet_csv = os.path.join(pet_folder, "QIN0139_Recorded_Statistics.csv")
    pet_scene = os.path.join(pet_folder, "QIN0139_Recorded_Run.mrb")
    if os.path.exists(pet_csv) or os.path.exists(pet_scene):
        raise RuntimeError("An output already exists. Select a new folder; existing files were kept.")
    # Refresh after any edits so the exported table describes the current scene.
    pet_stats.computeStatistics()
    pet_stats.exportToTable(pet_table)
    pet_stats.exportToCSVFile(pet_csv)
    pet_csv_ok = os.path.isfile(pet_csv) and os.path.getsize(pet_csv) > 0
    if not pet_csv_ok:
        raise RuntimeError("CSV save failed. The scene was not saved.")
    pet_scene_ok = bool(slicer.util.saveScene(pet_scene))
    pet_scene_ok = pet_scene_ok and os.path.isfile(pet_scene) and os.path.getsize(pet_scene) > 0
    print("CSV saved:", pet_csv_ok)
    print("Scene saved:", bool(pet_scene_ok))
    print("CSV:", pet_csv)
    print("Scene:", pet_scene)
    if not pet_scene_ok:
        raise RuntimeError("Scene save failed. Keep Slicer open; the CSV may already exist.")
    print("Reopen the MRB in a new scene to verify it. Keep imaging outputs out of GitHub.")

pet_save_run()
""")
