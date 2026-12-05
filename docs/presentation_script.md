# Bilingual demonstration script / 雙語示範講稿

This is a concise public text adaptation of the preparation script. Present-tense lines describe a demonstration to perform; they do not certify that every proposed check was completed in the recorded practice.\
本文件為準備講稿的精簡公開文字版。現在式句子描述示範時要執行的動作，不代表紀錄中的練習已完成每一項擬定檢查。

## 1. Purpose / 目的

Today I will demonstrate the PET segmentation workflow that I practised in 3D Slicer.\
今天我要示範我在 3D Slicer 中練習的 PET 分割流程。

I use an existing semiautomated tool and focus on source verification, mask review, quantitative measurements, and saving.\
我使用既有的半自動工具，重點在於來源確認、遮罩審視、定量量測及儲存。

## 2. Loading / 載入

I first import the DICOM folder into the database, then load the intended PET series with the PET SUV Plugin.\
我先將 DICOM 資料夾匯入資料庫，再使用 PET SUV Plugin 載入預定的 PET 序列。

I check that the intended SUVbw volume is selected for the following operations.\
我確認後續操作選取的是預定的 SUVbw 影像。

## 3. Units / 單位

I verify the quantity and unit code. The recorded source is labelled Standardized Uptake Value with units `{SUVbw}g/ml`.\
我確認物理量及單位代碼。紀錄中的來源標示為 Standardized Uptake Value，單位為 `{SUVbw}g/ml`。

SUVbw refers to standardized uptake value normalized by body weight. I keep the same source for segmentation and measurement.
SUVbw 指以體重標準化的標準攝取值；分割與量測使用相同來源。

## 4. Navigation / 定位

Appendix A positions the slice views and crosshair at the practice location for this case.\
附錄 A 將切面視圖及十字線定位至此個案的練習位置。

This changes the view only. It does not create a mask or move a mask that already exists.\
這只會改變檢視位置，不會建立遮罩，也不會移動既有遮罩。

## 5. Initial segmentation / 初始分割

In Segment Editor, I select the verified source, add a segment called Practice_Target, and activate PET Tumor Segmentation.\
在 Segment Editor 中，我選取已確認的來源，新增名為 Practice_Target 的區段，並啟用 PET Tumor Segmentation。

With Create new selected, I click near the centre of the intended target. The effect produces an initial mask for review.\
選取 Create new 後，我在預定目標的中心附近點擊；效果會產生供審視的初始遮罩。

## 6. Review / 審視

I deactivate the editing effect and inspect the entire mask in axial, coronal, and sagittal slices.\
我停用編輯效果，並在軸向、冠狀及矢狀切片中檢查完整遮罩。

I look for both missing target tissue and unwanted inclusion. The 3D surface helps me understand the shape but does not validate it.\
我同時檢查目標遺漏及不必要納入的部分；三維表面有助於理解形狀，但不能據此完成驗證。

## 7. Connectivity and correction / 連通性與修正

Appendix B counts connected regions and reports mask measurements without editing the segmentation.\
附錄 B 計算連通區塊並回報遮罩量測值，不會編輯分割。

I remove a smaller island only after confirming that it is unwanted. If the boundary needs refinement, I review the correction and calculate the measurements again.\
只有確認較小區塊不需要時，我才將其移除。若邊界需要修正，我會審視修正結果並重新計算量測值。

## 8. Statistics / 統計

I open Segment Statistics and use the same SUVbw volume. Appendix C provides a console route to create the statistics table.\
我開啟 Segment Statistics，使用相同的 SUVbw 影像；附錄 C 提供透過主控台建立統計表的方式。

The later practice output reported 1,240 voxels and a mask volume of 28.925 millilitres.\
後續練習輸出回報 1,240 個體素，遮罩體積為 28.925 毫升。

The mean SUVbw was 8.061 and the maximum SUVbw was 16.962. These are descriptive measurements, not segmentation accuracy scores.\
平均 SUVbw 為 8.061，最大 SUVbw 為 16.962；這些是描述性量測值，不是分割準確度分數。

For a new run, I report that run's values rather than trying to reproduce these numbers by changing the boundary.\
新的操作應回報該次數值，而非為了得到相同數字而改動邊界。

## 9. Saving / 儲存

I save the measurements as CSV and the scene as an MRB bundle in a chosen local folder.\
我在選定的本機資料夾中，將量測值存為 CSV，並將場景存為 MRB 封裝檔。

To verify a saved scene, I reopen it and check the volume, segment, and recalculated measurements.\
驗證已存場景時，我會重新開啟，確認影像、區段及重新計算的量測值。

If I have not performed this reopening check, I state that it remains to be done.\
如果尚未進行重新開啟檢查，我會明確說明這項檢查仍待完成。

## 10. Interpretation and closing / 解讀與結語

This exercise demonstrates a practical workflow. We did not compare the mask with an expert reference or establish clinical accuracy.\
本練習示範實際操作流程；我們未將遮罩與專家參考比較，也未確立臨床準確度。

The algorithm and extension come from the cited research team. Our contribution is the practical application, review, measurements, and bilingual explanation.\
演算法及擴充套件來自引用的研究團隊；我們的貢獻是實際應用、審視、量測及雙語說明。

Thank you for listening. I also thank my presentation partner for our collaboration.\
謝謝大家聆聽，也感謝報告夥伴與我共同完成這次合作。
