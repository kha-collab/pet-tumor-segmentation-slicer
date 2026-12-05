# Data, evidence, and contributions / 資料、證據與貢獻

## Dataset origin and access / 資料來源與存取

The practice case is QIN-HEADNECK-01-0139 from the QIN-HEADNECK collection, distributed through The Cancer Imaging Archive (TCIA). The original collection and accompanying research are credited in [references](references.md).\
練習個案為 QIN-HEADNECK 資料集中的 QIN-HEADNECK-01-0139，透過 The Cancer Imaging Archive（TCIA）提供。原始資料集及相關研究的引用資訊列於[參考資料](references.md)。

The official collection page, checked on 5 December 2026, lists DICOM images and segmentations under the NIH Controlled Data Access Policy. Its separate clinical spreadsheet is listed under CC BY 3.0. Those are distinct entries; the spreadsheet's license must not be treated as permission to redistribute the scans.
2026 年 12 月 5 日查核官方資料集頁面時，DICOM 影像與分割列於 NIH Controlled Data Access Policy；另列的臨床試算表則為 CC BY 3.0。兩者是不同項目，不可將試算表授權當作散布掃描影像的許可。

Use the official collection page and its current access instructions. An older tutorial download or the software's license does not establish dataset redistribution permission.\
請依官方資料集頁面及目前存取說明取得資料。較舊的教學下載連結或軟體授權，不足以證明資料集可重新散布。

No imaging download automation is included here. Raw scans, segmentation arrays, scene bundles, scan screenshots, and recordings containing scans remain outside this publication.\
本儲存庫未包含自動下載影像的程式。原始掃描、分割陣列、場景封裝、掃描截圖及含掃描的錄影均不在本次公開內容中。

## Evidence for the results / 結果證據

| Item / 項目 | What is established / 已確認內容 | Limit / 限制 |
| --- | --- | --- |
| Earlier cleaned practice / 較早清理後練習 | Author reported 1 region, 1,474 voxels, 34.384 mL, mean 7.508, max 16.962 / 作者回報上述數值 | The complete cleaned scene was not available for a fresh review here / 此次未取得完整清理後場景重新審查 |
| Available earlier initial scene / 可取得的較早初始場景 | Contains components of 1,474, 230, and 15 voxels; largest-component measurements agree with the earlier cleaned result / 含上述三個區塊，最大區塊量測與較早清理結果相符 | Initial scene has 1,719 voxels in total; it is not the cleaned scene / 初始場景合計 1,719 體素，並非清理後場景 |
| Later repeat practice / 後續重複練習 | Author's console output reported 1 region, 1,240 voxels, 28.925 mL, mean 8.061, max 16.962 / 作者主控台回報上述數值 | Later mask not available for independent recomputation / 未取得後續遮罩獨立重算 |
| Boundary review / 邊界審視 | Author reported checking all three views / 作者回報已檢查三個切面 | No independent expert reference or accuracy score / 無獨立專家參考或準確度分數 |
| Saving / 儲存 | Earlier CSV and MRB saves returned success / 較早 CSV 與 MRB 儲存回報成功 | The final recorded run's successful reopening was not documented in the available evidence / 現有證據未記錄最終錄影操作場景成功重開 |

Reported CSV values are rounded to three decimals. Full-precision values from the earlier initial scene's largest component were approximately 34.383732 mL, mean SUVbw 7.507666, and maximum SUVbw 16.961987.\
公開 CSV 的數值四捨五入至小數點後三位。較早初始場景最大區塊的較高精度數值約為 34.383732 毫升、平均 SUVbw 7.507666、最大 SUVbw 16.961987。

These two runs do not establish repeatability, method superiority, or sensitivity to one specific parameter. A direct boundary comparison would require the corresponding saved masks and recorded settings.\
兩次操作無法據此確立可重複性、方法優越性，或對單一參數的敏感度。直接比較邊界，需要相應的已存遮罩與設定紀錄。

## Code provenance and validation / 程式來源與驗證

The A–E helpers are adapted from the console appendices prepared during the course practice. A is a view-navigation aid; B reads a mask; C computes statistics; D saves locally; E reads metadata. None generates the PET tumour segmentation itself.
A–E 輔助程式改編自課程練習準備的主控台附錄。A 輔助視圖定位；B 讀取遮罩；C 計算統計；D 在本機儲存；E 讀取中繼資料。它們都不負責產生 PET 腫瘤分割本身。

Publication edits add source-unit and transform checks to measurement helpers, preserve explicit statistical plugin selection, and replace personal save paths with a folder chooser. D refreshes statistics before export and refuses to overwrite existing files.\
公開版新增來源單位與變換檢查，保留明確的統計外掛選擇，並將個人儲存路徑改為資料夾選擇視窗。D 在匯出前更新統計，且拒絕覆寫既有檔案。

Python syntax and repository contents were checked during preparation. The available initial NRRD arrays were used for an independent offline check of connected components and largest-component measurements. The revised helper scripts were not executed in a live Slicer application during repository preparation; their runtime behaviour still requires a local Slicer check.\
整理期間已檢查 Python 語法及儲存庫內容，並以可取得的初始 NRRD 陣列，獨立離線檢查連通區塊及最大區塊量測。整理儲存庫時，未在執行中的 Slicer 軟體測試修訂後輔助程式；執行行為仍需在本機 Slicer 確認。

## Contributions and publication scope / 貢獻與公開範圍

Kyaw Htin Aung carried out the documented practical exercise and participated in the collaborative course presentation. A presentation partner contributed to the joint preparation and presentation. The partner's slides and SOP are not republished here.\
丘寶廷執行本紀錄中的實作，並參與共同課程報告；報告夥伴也參與準備及發表。本儲存庫不重新刊登夥伴的簡報及 SOP。

ChatGPT assisted with bilingual drafting, code troubleshooting, and repository preparation. The upstream algorithm, software, data, and cited publications remain the work of their respective authors.
ChatGPT 協助雙語草擬、程式除錯及儲存庫整理；上游演算法、軟體、資料及引用文獻仍屬各自作者的成果。

There is no repository-wide license grant. Public visibility does not transfer ownership or supersede upstream terms. Obtain the relevant permissions for reuse; a future license choice should be made explicitly by the rights holder.\
本儲存庫未提供統一授權。公開可見不會移轉所有權，也不會取代上游條款。再利用須取得相關許可；未來授權應由權利人明確決定。
