# PET Tumor Segmentation with 3D Slicer
# 使用 3D Slicer 進行 PET 腫瘤分割

A bilingual course project documenting semiautomated PET segmentation, mask review, SUVbw measurements, and local scene export.\
本雙語課程專題記錄 PET 半自動分割、遮罩審視、SUVbw 量測與本機場景匯出的實作流程。

**Author / 作者:** Kyaw Htin Aung（丘寶廷） · Kaohsiung Medical University / 高雄醫學大學

**Course / 課程:** Special Topics on Positron Emission / 正子造影專題

**Status / 狀態:** Course presentation completed; this repository documents the practice. / 已完成課程報告；本儲存庫記錄實作成果。

## Project contribution / 專題內容

I used the existing **PET Tumor Segmentation** effect in 3D Slicer to practise a complete workflow and explain it in English and Traditional Chinese. This project does not implement a new segmentation algorithm or train a deep learning model.\
我使用 3D Slicer 既有的 **PET Tumor Segmentation** 效果，練習完整操作流程，並以英文及繁體中文說明。本專題未開發新的分割演算法，也未訓練深度學習模型。

- Verify the PET source and SUVbw metadata. / 確認 PET 來源與 SUVbw 中繼資料。
- Create an initial mask and inspect it in three planes. / 建立初始遮罩並檢查三個切面。
- Check connected components and calculate measurements. / 檢查連通區塊並計算量測值。
- Save a statistics table and a complete scene locally. / 在本機儲存統計表與完整場景。
- Explain the workflow with bilingual instructions and narration. / 以雙語操作說明及講稿解釋流程。

The segmentation method and extension are credited to Beichel and colleagues and the QIICR developers; see [references](docs/references.md).\
分割方法與擴充套件歸功於 Beichel 等研究者及 QIICR 開發團隊；詳見[參考資料](docs/references.md)。

## Start here / 從這裡開始

| Resource / 資源 | Purpose / 用途 |
| --- | --- |
| [Bilingual workflow](docs/workflow.md) | Step-by-step GUI workflow and appendix mapping / 逐步圖形介面流程與附錄對照 |
| [Presentation script](docs/presentation_script.md) | English–Traditional Chinese narration / 英文逐句對照繁體中文講稿 |
| [Practice measurements](results/practice_summary.csv) | Two separately identified practice runs / 分別標示的兩次練習結果 |
| [Data and provenance](docs/data_and_provenance.md) | Evidence, access conditions, limitations, and contributions / 證據、存取條件、限制與貢獻 |
| [Python helpers](scripts/README.md) | Optional Slicer console helpers A–E / 選用的 Slicer 主控台附錄 A–E |

## Workflow / 操作流程

```mermaid
flowchart TD
    A["Load PET and verify SUVbw / 載入並確認 SUVbw"] --> B["Locate target and create mask / 定位並建立遮罩"]
    B --> C{"Boundary acceptable for practice? / 練習邊界是否合適？"}
    C -- "Review again / 再次審視" --> D["Refine or remove unwanted regions / 修正或移除非目標區塊"]
    D --> C
    C -- "Proceed / 繼續" --> E["Measure on the PET grid / 在 PET 網格量測"]
    E --> F["Save locally and reopen to verify / 本機儲存並重開確認"]
```

The loop represents review and correction, not a claim of clinical validation.\
此循環代表審視與修正，不代表已完成臨床驗證。

## Reported practice results / 已回報的練習結果

| Measurement / 量測 | Earlier cleaned practice / 較早的清理後練習 | Later repeat practice / 後續重複練習 |
| --- | ---: | ---: |
| Connected regions, 6-neighbour / 六鄰接連通區塊 | 1 | 1 |
| Included voxels / 納入體素 | 1,474 | 1,240 |
| Mask volume, mL / 遮罩體積，毫升 | 34.384 | 28.925 |
| Mean SUVbw / 平均 SUVbw | 7.508 | 8.061 |
| Maximum SUVbw / 最大 SUVbw | 16.962 | 16.962 |

These values were reported during the practice sessions. They are descriptive measurements of two masks, not accuracy scores or repeated experimental trials. A shared SUVmax does not prove that two boundaries are identical or correct.\
這些數值來自練習時回報的輸出，描述的是兩個遮罩，並非準確度分數或重複實驗試驗。相同的 SUVmax 不代表兩個邊界相同或正確。

The later 1,240-voxel mask was not available for independent recomputation when preparing this repository. The available earlier initial scene contains additional disconnected regions; it must not be confused with the cleaned result. See [provenance](docs/data_and_provenance.md).\
整理本儲存庫時，未取得後續 1,240 體素遮罩以獨立重算。可取得的較早初始場景另含不相連區塊，不可與清理後結果混淆。詳見[來源紀錄](docs/data_and_provenance.md)。

## Recorded environment / 練習環境

| Item / 項目 | Recorded value / 紀錄值 |
| --- | --- |
| Application / 軟體 | 3D Slicer 5.12.4 on macOS |
| Extensions / 擴充套件 | PETTumorSegmentation; PETDICOMExtension |
| Collection and case / 資料集與個案 | QIN-HEADNECK; QIN-HEADNECK-01-0139 |
| Practice image / 練習影像 | PET only in the working package / 練習套件使用 PET 影像 |
| Quantity / 物理量 | Standardized Uptake Value |
| Unit code / 單位代碼 | `{SUVbw}g/ml` |
| Image dimensions / 影像尺寸 | 168 × 168 × 545 voxels |
| Approximate spacing / 近似體素間距 | 3.394 × 3.394 × 2.025 mm |

The full collection includes other imaging types. A study description containing “CT” does not establish that a CT volume was loaded in this exercise.\
完整資料集包含其他影像類型；研究描述含有「CT」字樣，不表示這次練習已載入 CT 影像。

## Data access and scope / 資料存取與範圍

Obtain imaging data through the [official TCIA collection page](https://www.cancerimagingarchive.net/collection/qin-headneck/) under the applicable access conditions. This repository provides documentation, helper code, and reported scalar measurements; it does not distribute scans, spatial masks, scene bundles, scan screenshots, or the partner's slide files.\
影像資料應依適用存取條件，從 [TCIA 官方資料集頁面](https://www.cancerimagingarchive.net/collection/qin-headneck/)取得。本儲存庫提供文件、輔助程式與已回報的純量量測值，不散布掃描影像、空間遮罩、場景封裝檔、掃描截圖或夥伴的簡報檔。

This is an educational workflow demonstration. No expert reference segmentation, Dice comparison, clinical validation, or performance benchmark was completed in this exercise.\
本專題為教學用操作流程示範；此次練習未完成專家參考分割、Dice 比較、臨床驗證或效能基準評估。

## Acknowledgements and reuse / 致謝與再利用

The course presentation was completed collaboratively with a presentation partner. This repository documents my practical work and the bilingual materials developed during preparation. ChatGPT assisted with drafting, translation, troubleshooting, and packaging; clinical validation is not implied.\
本課程報告由我與報告夥伴共同完成。本儲存庫記錄我的實作，以及準備期間整理的雙語材料。ChatGPT 協助草擬、翻譯、除錯及整理；這不表示已完成臨床驗證。

No repository-wide reuse license has been assigned here. Upstream software and data retain their own terms. See [data and provenance](docs/data_and_provenance.md) for the publication boundary and references for attribution.\
本儲存庫尚未指定統一的再利用授權；上游軟體與資料仍適用各自的條款。公開內容範圍請見[資料與來源紀錄](docs/data_and_provenance.md)，引用資訊請見參考資料。
