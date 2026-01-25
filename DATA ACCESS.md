# Data Access & Compliance

This repository is designed to be **fully runnable with synthetic data** and **SVORI-ready** for authorized users.

## What this repo includes
- A complete matching pipeline using **synthetic** data (safe to share publicly)
- A drop-in loader for **SVORI** files (restricted access)

## What this repo does NOT include
- No SVORI files
- No personally identifiable information (PII)
- No restricted-use datasets

## Running the project (Synthetic Mode)
1. Install requirements
2. Run `notebooks/01_synthetic_baseline_needs_matching.ipynb`

## Running the project (SVORI Mode — Authorized Users Only)
SVORI data is restricted via ICPSR. If you have approved access:
1. Place SVORI files locally in:
   - `data/svori/` (this folder is gitignored)
2. Run:
   - `notebooks/02_svori_service_need_fit_pipeline.ipynb`

## SVORI Access
To obtain SVORI data access, follow ICPSR restricted-use procedures for:
- ICPSR 27101 (SVORI evaluation data)
- ICPSR 35610 (service-need fit reanalysis package)

This repository supports compliant usage by requiring SVORI files to remain **local** and **unshared**.

> Reminder: This system is decision-support focused on **service fit**, not predicting criminal behavior.

