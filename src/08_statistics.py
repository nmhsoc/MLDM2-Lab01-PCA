import pandas as pd

from common import load_data, output_folder
from quality import FAULTS, STEEL_TYPES

TASK = '1.8_Statistical_Analysis'
TABLES = output_folder('tables', TASK)


def main():
    data = load_data()
    steel = data['Steel']
    manufacturing = data['Manufacturing']

    # Use original units so the means and variances describe the measurements.
    inputs = {
        'steel': steel.drop(columns=FAULTS + STEEL_TYPES),
        'manufacturing': manufacturing.drop(columns='DefectStatus')
    }

    for name, features in inputs.items():
        summary = pd.DataFrame()
        summary['Mean'] = features.mean()
        summary['Median'] = features.median()
        summary['Variance'] = features.var(ddof=1)
        covariance = features.cov()
        correlation = features.corr(method='pearson')

        summary.to_csv(TABLES / f'{name}_statistics.csv')
        covariance.to_csv(TABLES / f'{name}_covariance.csv')
        correlation.to_csv(TABLES / f'{name}_correlation.csv')
        print(name)
        print(summary.round(4))

    steel_type = steel['TypeOfSteel_A300'].map({1: 'A300', 0: 'A400'})
    fault_type = steel[FAULTS].idxmax(axis=1)
    counts = pd.crosstab(steel_type, fault_type, rownames=['Steel type'])
    percentages = counts.div(counts.sum(axis=1), axis=0) * 100
    counts.to_csv(TABLES / 'fault_counts_by_steel.csv')
    percentages.round(2).to_csv(TABLES / 'fault_percent_by_steel.csv')
    print(percentages.round(2))

    groups = manufacturing.groupby('DefectStatus')['DefectRate']
    print(groups.mean())
    groups.mean().to_csv(TABLES / 'mean_defect_rate_by_status.csv')


if __name__ == '__main__':
    main()
