# Practical workflow / 實作流程

This text edition consolidates the completed practice and its revised bilingual manual. It uses fresh step numbers; these are not page references to the earlier Word files.\
此文字版整合已完成的練習與修訂雙語手冊，採用新的步驟編號，不是先前 Word 檔的頁碼對照。

## 1. Prepare Slicer / 準備 Slicer

Use the recorded environment, 3D Slicer 5.12.4 on macOS, when reproducing the course workflow. Check Extensions Manager for PETTumorSegmentation and PETDICOMExtension, then restart if an installation requires it. Other versions may arrange controls differently.\
重現課程流程時，可使用紀錄中的 macOS 版 3D Slicer 5.12.4。在 Extensions Manager 確認 PETTumorSegmentation 與 PETDICOMExtension；若安裝要求重新啟動，先完成重啟。其他版本的控制項排列可能不同。

Save any previous work before choosing File → Close Scene. Closing the scene does not remove imported entries from the DICOM database.\
選擇 File → Close Scene 前，先儲存原有成果。關閉場景不會移除 DICOM 資料庫中已匯入的項目。

## 2. Import and load one PET source / 匯入並載入一個 PET 來源

Open DICOM → Import DICOM files. Select the extracted DICOM folder, complete the import, then select the patient, study, and PET series.\
開啟 DICOM → Import DICOM files，選取已解壓縮的 DICOM 資料夾。匯入完成後，選取個案、研究及 PET 序列。

For the recorded loading route, open Advanced and Examine if needed. Uncheck alternative readers, select the loadable ending in SUVbw whose Reader is PET SUV Plugin, then click Load once. Confirm that one intended SUVbw volume appears in Loaded data.\
依本次紀錄的載入方式，必要時開啟 Advanced 並按 Examine。取消其他替代讀取項目，選取名稱結尾為 SUVbw、Reader 為 PET SUV Plugin 的項目，再點一次 Load。確認 Loaded data 中出現一個預定的 SUVbw 影像。

PET SUV Plugin and Real World Value Mapping are related loading mechanisms. Seeing both choices is not evidence of an error, and selecting both earlier does not by itself prove that a second SUV conversion occurred.
PET SUV Plugin 與 Real World Value Mapping 是相關的載入機制。看到兩種選項不代表錯誤；先前同時選取兩者，也不能單憑這點認定曾發生第二次 SUV 換算。

## 3. Verify geometry and units / 確認幾何與單位

Search Modules for Volumes and select the intended PET volume. The recorded image dimensions were 168 × 168 × 545, with approximately 3.394 × 3.394 × 2.025 mm spacing.\
在 Modules 搜尋 Volumes，並選取預定 PET 影像。紀錄中的影像尺寸為 168 × 168 × 545，間距約為 3.394 × 3.394 × 2.025 毫米。

Run optional Appendix E to inspect the coded quantity and units: Standardized Uptake Value and `{SUVbw}g/ml`. A name ending in SUVbw alone is insufficient. The metadata describe the values but do not independently verify scanner calibration or all DICOM conversion inputs.\
可執行附錄 E，查看編碼物理量與單位：Standardized Uptake Value 及 `{SUVbw}g/ml`。僅有 SUVbw 名稱後綴並不足夠。中繼資料說明數值的標示，但不能獨立驗證掃描儀校正或所有 DICOM 換算輸入。

Keep this same source for segmentation and statistics. Do not apply another SUV conversion to a volume already converted to SUVbw. A display window change does not change the stored voxel values.\
分割與統計皆使用同一來源。已轉成 SUVbw 的影像不要再次換算 SUV；調整顯示窗寬不會改變儲存的體素值。

## 4. Position the views / 定位視圖

For the original geometry of QIN0139 only, Appendix A positions the views at RAS (41.3, 220.1, −980.2) mm. It creates no segmentation and moves no existing mask. This coordinate is a practice navigation aid, not a diagnosis or universal tumour location.\
僅對具有原始幾何的 QIN0139，附錄 A 會將視圖定位至 RAS（41.3、220.1、−980.2）毫米。它不會建立分割，也不會移動既有遮罩。此座標是練習定位工具，不是診斷或通用腫瘤位置。

The recorded slice bars show red S −980.2, green A 220.1, and yellow L −41.3 mm. Scroll through slices to inspect the target; Shift with mouse movement can coordinate slice navigation. Confirm the anatomical target before placing a segmentation seed.\
紀錄中的切面色條顯示紅色 S −980.2、綠色 A 220.1、黃色 L −41.3 毫米。捲動切片檢查目標；按住 Shift 並移動滑鼠可連動切面。放置分割種子點前，先確認解剖目標。

## 5. Add a segment / 新增區段

Open Segment Editor, choose the verified SUVbw source, click Add, and name the segment Practice_Target. Select its row.\
開啟 Segment Editor，選擇已確認的 SUVbw 來源，點 Add，將區段命名為 Practice_Target，並選取該列。

The coloured square sets a display colour. Adding an empty segment does not select image voxels, so no coloured overlay is expected yet.\
彩色方塊代表顯示顏色。新增空白區段不會選取影像體素，因此此時尚無彩色遮罩是正常的。

## 6. Create the initial mask / 建立初始遮罩

Find the PET Tumor Segmentation effect by its tooltip. Scroll the effect toolbar if necessary. Select Create new, then make one ordinary left click near the centre of the intended practice target and wait for the result.\
以滑鼠提示文字找到 PET Tumor Segmentation 效果；必要時捲動效果工具列。選 Create new，在預定練習目標的中心附近普通左鍵點一次，然後等待結果。

The existing PET extension performs the segmentation. The Python helpers in this repository do not run a new segmentation algorithm. A wrong seed can produce a wrong region even when the source volume is correct.\
分割由既有 PET 擴充套件執行。本儲存庫中的 Python 輔助程式不會執行新的分割演算法。即使來源影像正確，錯誤種子點仍可能產生錯誤區域。

## 7. Inspect all planes and the surface / 檢查三個切面及表面

Deactivate the effect before navigating so that review clicks do not create another region. Toggle the segment's eye icon to compare PET with and without the overlay.\
瀏覽前先停用效果，避免審視時的點擊產生另一個區域。切換區段的眼睛圖示，比較有無遮罩時的 PET 影像。

Inspect the full extent in axial, coronal, and sagittal slices. Check both missed parts and unwanted inclusion. Show 3D displays a surface representation; it does not certify the boundary.\
在軸向、冠狀及矢狀切片中檢查完整範圍，同時確認遺漏及不必要納入的部分。Show 3D 顯示的是表面表示，不會認證邊界正確性。

## 8. Check connected regions / 檢查連通區塊

Run Appendix B with the intended segment and SUVbw source selected. It reads the mask on the PET grid and reports six-neighbour connected regions, voxel count, volume, mean SUVbw, and maximum SUVbw. It does not edit the mask.\
選好預定區段及 SUVbw 來源後執行附錄 B。它在 PET 網格讀取遮罩，回報六鄰接連通區塊數、體素數、體積、平均及最大 SUVbw，不會修改遮罩。

For the original practice geometry, volume in mL is voxel count × voxel spacing product in mm³ ÷ 1000. Use untransformed nodes for these simple helpers; parent transforms or a changed grid require additional handling.\
對原練習幾何，體積（毫升）等於體素數 × 體素間距乘積（立方毫米）÷ 1000。這些簡單輔助程式適用於未套用父層變換的節點；若有變換或網格變更，需要額外處理。

## 9. Correct only what needs correction / 僅修正需要修正之處

If the whole boundary is too large or small, consider Global refinement. If one portion needs correction, consider Local refinement. Select a point where the desired boundary should pass and review the updated result. Create new adds a region to the current segment; it is not a general boundary adjustment.\
若整體邊界過大或過小，可考慮 Global refinement；若僅局部需要修正，可考慮 Local refinement。選取理想邊界應經過的位置，並重新審視結果。Create new 是在目前區段新增區域，不是一般的邊界調整。

Use Islands → Keep largest island only after confirming that the largest component is the intended target and all smaller components are unwanted. One connected region does not prove an anatomically correct mask.\
只有確認最大區塊為預定目標，而且所有較小區塊都不需要時，才使用 Islands → Keep largest island。只有一個連通區塊不代表遮罩在解剖上正確。

Splitting, Sealing, Assist centering, and Necrotic mode are optional tools. This project did not systematically evaluate them. After any edit, review all planes and recalculate measurements.
Splitting、Sealing、Assist centering 與 Necrotic mode 是選用工具；本專題未逐項系統性評估。任何修改後，應重新檢查三個切面並重算量測值。

## 10. Calculate Segment Statistics / 計算區段統計

Use the Modules search to open Segment Statistics. Select the segmentation and the same SUVbw scalar volume. For the documented comparison, use Scalar volume statistics consistently; do not mix a mesh-derived volume with a voxel-derived volume without stating the difference.\
使用 Modules 搜尋開啟 Segment Statistics，選取分割及相同的 SUVbw 純量影像。本次紀錄的比較一致使用 Scalar volume 統計；若混用網格表面體積與體素體積，必須說明其差異。

Appendix C provides the console route and produces Recorded_Statistics. It includes all segments in the chosen segmentation; the documented practice uses a single segment. SUVmax is the largest included voxel value and is not SUVpeak.\
附錄 C 提供主控台操作方式，產生 Recorded_Statistics。它納入所選分割節點的所有區段；本次練習只有一個區段。SUVmax 為納入體素中的最大值，並非 SUVpeak。

## 11. Save with explicit names / 使用明確檔名儲存

After completing edits, run C and then D in the same Slicer session. D asks for the exact destination folder and saves QIN0139_Recorded_Statistics.csv and QIN0139_Recorded_Run.mrb there. It stops if either file already exists. Choose another folder for a new run.\
完成修改後，在同一次 Slicer 工作階段依序執行 C、D。D 會要求選擇確切目的資料夾，並在該處儲存 QIN0139_Recorded_Statistics.csv 與 QIN0139_Recorded_Run.mrb。若任一檔案已存在，程式會停止；新的操作請選另一個資料夾。

The repository edition of D recomputes the current table before export. Keep the same segmentation and source selected. The CSV holds measurements; MRB bundles the scene and its imaging data. Keep both locally and follow data-sharing conditions before sending them elsewhere.\
本儲存庫版本的 D 會在匯出前重算目前統計表；請維持選取相同分割及來源。CSV 保存量測值；MRB 封裝場景及影像資料。兩者均保留在本機，傳送前應遵守資料分享條件。

## 12. Verify reopening / 重新開啟確認

Check that saving succeeded and files are nonempty. In a new scene, reopen the MRB, verify the intended volume and segment, and regenerate statistics for comparison. A successful save message alone is not a reopening test.\
確認儲存成功且檔案非空白。在新場景重新開啟 MRB，確認預定影像與區段，並重算統計比較。僅有儲存成功訊息，不等同於重新開啟測試。

For a recording, capture the complete sequence and report the values from that run. The repository's reference numbers must not be copied into a new result table to force a match.\
若錄製操作，應錄下完整流程，並回報該次操作的數值。不要將本儲存庫參考數字填入新的結果表，強行製造一致。

## Appendix map / 附錄對照

| Appendix / 附錄 | Function / 功能 | Timing / 時機 |
| --- | --- | --- |
| E | Verify SUVbw metadata / 確認 SUVbw 中繼資料 | After loading / 載入後 |
| A | Position views only / 僅定位視圖 | Before creating the mask / 建立遮罩前 |
| B | Inspect the selected mask / 檢查所選遮罩 | After creation and edits / 建立與修改後 |
| C | Compute the statistics table / 計算統計表 | After boundary review / 邊界審視後 |
| D | Export CSV and MRB locally / 本機匯出 CSV 與 MRB | Immediately after C / 緊接 C 之後 |

Remember: verify → locate → segment → review → measure → save → reopen.\
口訣：確認 → 定位 → 分割 → 審視 → 量測 → 儲存 → 重開。

Technical sources: [references 1–6](references.md). The dataset-specific actions and practice observations come from the author's recorded work.\
技術來源：[參考資料 1–6](references.md)。個案操作與練習觀察來自作者的實作紀錄。
