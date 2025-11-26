# FIJI Macros — Hydrogel Plate QC

This folder contains the FIJI `.ijm` scripts used for **automatic quality control** and **pre-processing** of hydrogels imaged in high-throughput plates.

These macros are used before handing data over to Python scripts for height/profile extraction and plate-tiling visualization.

---

## Available macros

| Macro                                      | Function                                                                                                           |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| **AutoDetectionGood&BadGels_1.ijm**        | Automatically detects wells containing good vs bad gels based on thresholded projection metrics                    |
| **MoveMeniscusFilesInAnotherFolder_2.ijm** | Identifies wells affected by strong meniscus artefacts and relocates them into a separate folder                   |
| **HowGoodIsYourGel_3.ijm**                 | Secondary QC evaluation — computes score/quality metrics to rank gel uniformity and shape consistency across wells |

These macros may be run independently, but using them in sequence yields the most structured dataset for downstream Python analysis.

---

## Workflow (recommended usage sequence)

### **Step 1 — Automatic gel QC**

Run:

```
AutoDetectionGood&BadGels_1.ijm
```

This performs:

* automatic detection of hydrogel presence
* classification of wells (`good` / `bad`)
* segmentation based on thresholded projection

Output typically consists of two folders:

```
GOOD/
BAD/
```

Only `GOOD/` wells are recommended for downstream height measurement.

---

### **Step 2 — Identify and separate meniscus artefacts**

Run:

```
MoveMeniscusFilesInAnotherFolder_2.ijm
```

Purpose:

* detect wells with strong meniscus curvature or uneven illumination
* move those images into a separate folder for manual inspection

Resulting structure may look like:

```
GOOD/
MENISCUS_FLAGGED/
BAD/
```

We suggest continuing analysis only with wells from `GOOD/`.

---

### **Step 3 — Quantify gel quality**

Run:

```
HowGoodIsYourGel_3.ijm
```

This macro computes more detailed QC metrics such as:

* uniformity of thickness distribution
* shape regularity
* signal coverage

Output folder may contain:

```
QC_SCORES/
    wellID.csv
    wellID_score.txt
```

At this point, wells are filtered and ranked, ready for quantitative Python analysis.

---

## FIJI version & dependencies

* Tested in **FIJI 2.x** (ImageJ bundled)
* Requires standard distribution — no external plugins needed
* Supports `.tif`, `.nd2`, or FIJI-readable formats

Download FIJI:
[https://fiji.sc/](https://fiji.sc/)

---