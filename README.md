# MLDM II · Lab 01 | Manufacturing defects

[Read the report (PDF)](Lab01_22BI13173_report.pdf) · [Word document](Lab01_22BI13173_report.docx)

## Project Structure

```text
MLDM2-Lab01-PCA/
├── datasets/          # Dataset sources and download instructions
├── src/               # Python scripts for each lab task
├── outputs/
│   ├── figures/       # Boxplots, heatmaps and PCA visualizations
│   ├── tables/        # Statistical results and PCA calculations
│   └── transformed/   # Standardized data and PCA scores (local only)
├── Lab01_22BI13173_report.pdf
├── Lab01_22BI13173_report.docx
├── run_all.py         # Runs all analysis scripts in order
├── requirements.txt   # Python dependencies
├── .gitignore
└── README.md
```

Each output folder groups files by lab section. Running the analysis creates `outputs/transformed/` locally. Git excludes this folder and the original CSV files.

## Run the analysis

Follow [the dataset instructions](datasets/README.md), then run these commands from Lab01.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
```

Run section 1.6 before running 2.1 on its own.

| Section | Command | Result |
|---|---|---|
| 1.1 | `python src/01_dataset.py` | [Tables](outputs/tables/1.1_Dataset_Description) |
| 1.2 | `python src/02_features.py` | [Tables](outputs/tables/1.2_Feature_Types) |
| 1.3 | `python src/03_quality.py` | [Tables](outputs/tables/1.3_Data_Quality_Assessment) · [Figures](outputs/figures/1.3_Data_Quality_Assessment) |
| 1.4 | `python src/04_cleaning.py` | [Tables](outputs/tables/1.4_Data_Cleaning) |
| 1.5 | `python src/05_integration.py` | [Tables](outputs/tables/1.5_Data_Integration) |
| 1.6 | `python src/06_transformation.py` | [Tables](outputs/tables/1.6_Data_Transformation) · Local data in `outputs/transformed/1.6_Data_Transformation/` |
| 1.7 | `python src/07_target.py` | [Tables](outputs/tables/1.7_Target_Variables) |
| 1.8 | `python src/08_statistics.py` | [Tables](outputs/tables/1.8_Statistical_Analysis) |
| 1.9 | `python src/09_correlation.py` | [Tables](outputs/tables/1.9_Correlation_Analysis) · [Figures](outputs/figures/1.9_Correlation_Analysis) |
| 2.1 | `python src/10_pca.py` | [Eigenvalues and eigenvectors](outputs/tables/2.1_Principal_Component_Analysis). Reduced data are generated locally in `outputs/transformed/2.1_Principal_Component_Analysis/`. |
| 2.2 | `python src/11_explained_variance.py` | [Variance plots](outputs/figures/2.2_Explained_Variance) and [first versus last two components](outputs/tables/2.2_Explained_Variance/variance_comparison.csv). Run 2.1 first. |
| 2.3 | `python src/12_component_selection.py` | [Dimension reduction and reconstruction error](outputs/tables/2.3_Component_Selection/component_selection.csv) for every component count. Requires 1.6 and 2.1. |
| 2.4 | `python src/13_visualization.py` | [PC1 and PC2 by class](outputs/figures/2.4_Two_Dimensional_Visualization). Run 1.6 and 2.1 first. |

## Analysis decisions

## 1.1 Dataset description
Each steel record describes a defect on a plate. Each manufacturing record describes production conditions. We keep the two files separate because they have no shared record ID.

## 1.2 Feature types
We set aside all seven steel labels and DefectStatus so the answers cannot influence the later PCA. The two steel indicators identify the same material choice. We check them together because each plate should have exactly one steel type.

The steel file records pixel positions and areas in whole units. Plate thickness is a physical measurement recorded at limited precision. Outside_Global_Index takes only three values (0, 0.5 and 1), so we exclude it from the continuous outlier screen. ProductionVolume and SafetyIncidents count events or units. We treat DeliveryDelay and MaintenanceHours as discrete at their recorded precision.

## 1.3 Data quality assessment
We check coordinate and brightness limits in each row. A reversed pair would make the recorded range invalid. We also check the label codes and screen production records for negative values and rates outside 0–100. These checks cannot verify the original measurements.

We apply the 1.5 × IQR rule separately to each measurement. We exclude steel type codes and target columns because their numbers identify categories. A row can exceed several limits, so we count it once in the summary.

**Figure 1.** Steel measurements with the most flagged values.

The checks found no missing cells or duplicate rows. The IQR screen flagged 824 of 1,941 steel records and no manufacturing records. Pixels_Areas reached 152,655 pixels, far above the upper limit of 1,929. A large defect can also increase total brightness because more pixels contribute to the sum. Removing every flagged row would discard 42.45% of the steel data and could underrepresent large defects. We keep all rows for review in Section 1.4.

## 1.4 Cleaning decision
Removing all flagged records would leave only 23 of 391 K_Scatch samples. We kept the flagged records because the checks found no evidence of recording errors. Both input files remain unchanged.

## 1.5 Data integration
Neither file identifies a shared product or production batch. Row order does not link the two sources. We analyze them separately.

## 1.6 Standardization
We keep A300 because A400 equals 1 minus A300. We exclude target columns and scale each remaining input separately using the population standard deviation. The script regenerates `outputs/transformed/1.6_Data_Transformation/` in the original row order. These files are excluded from Git.

## 1.7 Target variables
Steel has one fault type per record. Manufacturing uses 0 for low defects and 1 for high defects ([label description](https://www.indatlas.com/datasets/predicting-manufacturing-defects-dataset/)). We keep both targets separate from PCA inputs.

## 1.8 Statistical analysis
Use the original 25 numerical steel inputs and 16 manufacturing inputs. Outside_Global_Index is included as a discrete numerical variable. Variance and covariance use the sample denominator (n − 1). The steel percentages use each material type as the denominator.

## 1.9 Correlation analysis
We ranked unique input pairs by absolute Pearson correlation. The strongest pair was Y_Minimum and Y_Maximum for steel (r ≈ 1). For manufacturing, DeliveryDelay and DowntimePercentage had the largest absolute correlation (r = 0.0462).

## 2.1 Principal component analysis
Use the standardized inputs from 1.6. Keep the smallest number of components that explains at least 90% of the variance. Check the eigenvalues and projected data against scikit-learn using full SVD.

## 2.2 Explained variance
The first two components explain 44.53% of steel variance and 13.85% of manufacturing variance.

## 2.3 Component selection
At half the original dimensions, steel retains 96.14% of variance with 13 PCs. Manufacturing retains 52.78% with 8 PCs. Reconstruction error is measured on the standardized inputs.

## 2.4 Visualization
Labels supply the point colors after projection. The steel figure includes both the complete projection and a closer view of the dense region.

## 2.5 Findings
The 90% target requires 10 PCs for the 26 steel inputs and 15 PCs for the 16 manufacturing inputs. The second dataset gains little from reducing dimensions at this threshold. The 2D plots alone do not establish classification accuracy.
