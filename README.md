# Human-driven and Autonomous Vehicles Interaction

> VR driving simulation study on driver interaction behavior with Autonomous Vehicles (AV) vs. Human-driven Vehicles (HV).

## Introduction

This project runs driving simulation experiments based on the **CARLA simulator + a VR headset (with eye tracking)**. The driver drives an ego vehicle approaching and passing through an intersection, where the crossing vehicle coming from the right is either an **autonomous vehicle (AV)** or a **human-driven vehicle (HV)**. Vehicle dynamics data and driver gaze data are recorded to analyze behavioral differences (speed, distance, time headway, time-to-collision, gaze behavior, etc.) when the driver interacts with the two types of vehicles, and causal inference methods are used to evaluate the effect of AV/HV on driver behavior.

## Requirements

- Python 3.x
- Jupyter Notebook
- pandas, numpy, matplotlib, seaborn
- openpyxl (read/write Excel)
- opencv-python (video frame splitting)
- [econml](https://github.com/py-why/EconML) (DML causal inference)
- [causalinference](https://github.com/laurencium/causalinference) (OLS / PSM causal inference)
- shap (feature importance)

## Project Structure

```
.
├── export_data.py                     # Main data-export script: parses CARLA recorder.txt -> Excel
├── DML_causal_inference.ipynb         # Double machine learning (DML) causal inference + SHAP feature importance
├── OLSandPSM.ipynb                    # OLS regression and propensity score matching (PSM) causal inference
├── 95%CI.py                           # CATE point estimates and 95% confidence interval plots
├── distribution_density_*.py          # Distribution density plots for each metric (TTC, time headway, leading-vehicle speed, etc.)
├── overall_curve_*.py                 # Overall change curves of ego speed / following distance around the event
├── feature_importance_*.py            # Model feature importance histograms
├── gaze_*.py                          # Eye-movement visualization (gaze duration, gaze object, pupil focus heatmap)
├── split_frames.py                    # Split driving recordings into frame images
├── convert_excel_to_csv.ipynb         # Batch Excel -> CSV conversion
├── batch_delete_csv.py                # Batch-clean CSV files in the experiment output directory
├── rename_copy_to_cut.py              # Batch-rename "copy" files to the "cut" naming
├── compress_all_csv_to_zip.py         # Package all CSV files into a single ZIP
└── compress_all_raw_excel_to_zip.py   # Package all raw Excel files into a single ZIP
```

## Data Workflow

The raw experimental data is output by the CARLA simulation process (`recorder.txt`, located in the CARLA save directory, e.g. `C:/Users/<user>/AppData/Local/CarlaUE4/Saved`), and contains:

- **Timestamps**: CARLA simulation timestamp, device timestamp, frame sequence number;
- **Vehicle state**: ego position/orientation/speed, throttle/brake/steering, intersection-vehicle and leading-vehicle position and speed;
- **Eye-tracking data**: left/right gaze direction (GazeDir), gaze origin (GazeOrigin), pupil position (PupilPosition), pupil diameter, eyelid openness, gaze validity, etc.;
- **Derived metrics**: intersection-vehicle speed, distance between ego and intersection vehicle, time headway, time-to-collision (TTC).

Typical processing flow:

1. **export_data.py**: reads `recorder.txt`, parses it frame by frame, writes to Excel (~70 fields), and computes derived safety metrics;
2. **convert_excel_to_csv.ipynb**: batch-converts Excel to CSV for direct pandas analysis;
3. **split_frames.py**: if eye-movement footage verification is needed, splits the driving recording into frames;
4. Data analysis and causal inference (see the next section);
5. Plot scripts generate the figures required for the paper.

> ⚠️ The raw data path in the scripts (`C:/Users/11/AppData/Local/CarlaUE4/Saved`) is the author's local path — modify it to match your own environment before running. Parameters such as `treatment_indexes` and vehicle Actor IDs (e.g. `IntersectionVehicleId`) also need to be adjusted to your actual experimental data.

## Causal Inference

Because the experimental sample size is limited, a simple causal inference framework is used to evaluate the effect of "the crossing vehicle being AV (T=1) or HV (T=0)" on driver behavior:

- **OLSandPSM.ipynb**: OLS regression + propensity score matching/stratification (causalinference package);
- **DML_causal_inference.ipynb**: double machine learning (DML) estimation of conditional average treatment effects (CATE), plus SHAP feature importance analysis;
- **95%CI.py**: plots the 95% confidence intervals of CATE for each subgroup.

## Visualization

Paper figure scripts:

| Script | Content |
| --- | --- |
| `distribution_density_TTC.py` | Time-to-collision (TTC) distribution density |
| `distribution_density_timeHeadway.py` | Time headway distribution density |
| `distribution_density_leadingVehicleVel_AV.py` / `_HV.py` | Leading-vehicle speed distribution under AV / HV scenarios |
| `overall_curve_egoSpeed.py` | Overall ego-speed curve around the event |
| `overall_curve_Distance.py` | Overall ego-to-leading-vehicle distance curve around the event |
| `feature_importance_histogram.py` | SHAP feature importance histogram (can be changed to show only the top 6) |
| `gaze_object_types_histogram copy.py` | Histogram of the number of gazed object types (AV vs HV) |
| `max_gaze_duration_histogram.py` | Histogram of the maximum single gaze duration (AV vs HV) |
| `gaze_distribution_heatmap_left_eye.py` / `_right_eye.py` | Pupil focus-position heatmap during the intersection-approach phase |

## Quick Start

```bash
# 1. Install dependencies
pip install pandas numpy matplotlib seaborn openpyxl opencv-python econml causalinference shap jupyter

# 2. Export the experimental data (modify the recorder.txt path and vehicle IDs inside the script as needed)
python export_data.py

# 3. Open the analysis notebooks
jupyter notebook OLSandPSM.ipynb
jupyter notebook DML_causal_inference.ipynb

# 4. Run the plot scripts to generate figures
python distribution_density_TTC.py
python overall_curve_egoSpeed.py
```

## Reference

- The causal inference modeling process references: <https://blog.csdn.net/weixin_38008864/article/details/104191299>

## License

The code in this project is for research use only.
