Here is a clean, polished version of what you wrote — **fully formatted, ready to paste into your `python/README.md`** (no broken spacing, consistent headings, improved readability, same structure preserved).

---

# High-throughput Hydrogel Plates

This folder contains the Python scripts used to process high-throughput hydrogel plate data:

1. `hydrogel_profile_extraction.py`
   – extracts and plots height profiles from z-stacks or height maps

2. `tiling_high_throughput_plate.py`
   – builds a composite plate map from individual well images (e.g. PNGs)

These scripts are intended to be run stepwise as part of the analysis described in the manuscript.

---

## 1. Environment setup

From the **repository root**, create and activate an environment (optional but recommended), then install dependencies:

```bash
cd python
pip install -r requirements.txt
```

---

# 1. `hydrogel_profile_extraction.py`

### **Goal**

This script processes a folder of **z-stack TIFF files** and generates:

* a **height map** per stack
* smoothed **height profiles** along the central line of each well
* an **average height profile** across all wells
* printed **gel length** values (µm)

Detection is based on intensity thresholding and 3D morphological smoothing to estimate the z-extent of the hydrogel.

---

## **1. Script configuration and usage**

At the top of the script you will find editable parameters:

```python
# Path to the folder containing your .tif z-stacks
folder_path = r'/path/to/your/z-stacks'      # Folder containing .tif stacks
xy_um_pix = YOUR_XY_PIXEL_SIZE_IN_UM        # e.g. 0.67 (micrometers per pixel)
step_um = YOUR_Z_STEP_SIZE_IN_UM            # e.g. 2 (µm per z-step)
```

You **must update these values** before running:

| Parameter     | Meaning                                     |
| ------------- | ------------------------------------------- |
| `folder_path` | Location of `.tif` z-stacks                 |
| `xy_um_pix`   | Pixel size of your microscope in XY (µm/px) |
| `step_um`     | Z-step between imaging planes (µm)          |

Optional parameters inside the script:

| Parameter     | Effect                                      |
| ------------- | ------------------------------------------- |
| `title`       | Plot title                                  |
| `window_size` | Smoothing window for profile (default = 15) |

---

Here is the **PyCharm-formatted section for the second script**, clean, structured, and ready to paste directly into your existing `python/README.md`.

---

# 2. `tiling_high_throughput_plate.py`

### **Goal**

This script assembles **individual well images** (e.g., PNGs from FIJI outputs or projection snapshots) into a **full composite plate map**.
It is designed for:

* 96-well or 384-well hydrogel plates
* visualization of full-plate quality trends
* generating a publishable, labelled plate-overview image

---

## **Script configuration and usage**

Editable parameters at the top of the script:

```python
# Folder containing individual well PNG images
folder_path = r'/path/to/well_images'

# Output destination for the composite plate map
output_image_path = r'/path/to/output/CompositeImage.png'

# Plate format (modify based on well type)
rows = ['A','B','C','D','E','F','G','H',   # 96-well = A–H
        'I','J','K','L','M','N','O','P']   # 384-well = A–P
cols = range(1,25)  # 384-well (1–24); for 96-well use 1–12
```

Before running, update:

| Variable            | Meaning                                   |
| ------------------- | ----------------------------------------- |
| `folder_path`       | folder where well `.png` files are stored |
| `output_image_path` | save location for the generated composite |
| `rows / cols`       | must match plate format (96 or 384)       |

### File naming requirement

The script identifies wells using the pattern:

```
WellA01   WellB12   WellP24
```

Format expected:

```
Well<ROW><COLUMN>
```

Examples of valid filenames:

```
Hydrogel_WellA01.png
QC_WellF07_Height.png
Plate1_WellC12_Project.png
```

Undetected wells are skipped but the script continues.

---

