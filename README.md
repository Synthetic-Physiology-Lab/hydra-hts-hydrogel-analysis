# High-throughput Hydrogel Analysis

This repository contains the FIJI macros and Python code used in the analysis of high-throughput hydrogel plates for the paper:

**Fabrication of cell culture HYDrogels by Robotic liquid handling Automation for high-throughput drug testing**  
E. Torchia, M. Di Sante, B. Horda, M. Mihajlovic, J. Zimmermann, M. Pezzotti, E. Cimetta, S. Gabriele, F. Auricchio, J. U. Lind, A. Enrico, F. S. Pasqualini.

The analysis pipeline integrates FIJI and Python to:

- Automatic classification of wells (good vs bad hydrogels) using FIJI.
- Extraction of height profiles and hydrogel thickness metrics from z-stacks.
- Whole-plate visualization (tiling / layout maps) using Python.

---

## Repository structure

- `fiji/` – FIJI macros for:
  - well-level quality control
  - detection of good and bad gels
  - meniscus and artefact handling

- `python/` – Python scripts for:
  - hydrogel height and profile extraction
  - z-stack processing
  - whole-plate tiling and visualization

- `data/example_input/` – Small example images for testing  
- `data/example_output/` – Example QC maps and plots

---

## Requirements

### FIJI
Download from: https://fiji.sc

### Python
- Python 3.10+  
- Install dependencies from `python/requirements.txt`:

```bash
cd python
pip install -r requirements.txt
