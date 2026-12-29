import pandas as pd

from common import load_data, output_folder
from quality import FAULTS, steel_measurements, check_values, find_outliers

TASK = '1.4_Data_Cleaning'
TABLES = output_folder('tables', TASK)


def main():
    data = load_data()
    steel, production = data['Steel'], data['Manufacturing']
    for name, frame in data.items():
        if frame.isna().sum().sum() > 0:
            raise ValueError(f'Check missing values in {name}.')

    if check_values(steel, production).sum() > 0:
        raise ValueError('Review missing or inconsistent records before proceeding.')

    rows = {}
    for name, frame in data.items():
        unique = frame.drop_duplicates()
        rows[name] = [len(frame), len(unique), len(frame) - len(unique)]
        data[name] = unique
    summary = pd.DataFrame.from_dict(rows, orient='index', columns=['Before', 'After', 'Removed'])
    summary.to_csv(TABLES / 'cleaning_summary.csv')
    print(summary)

    # Simulate removal only. Large defects may be valid.
    steel = data['Steel']
    measures = steel_measurements(steel)
    _, flagged = find_outliers(measures)
    total = steel[FAULTS].sum()
    affected = steel.loc[flagged, FAULTS].sum()
    impact = pd.DataFrame({'Original': total, 'Flagged': affected,
                           'If removed': total - affected,
                           'Flagged (%)': (100 * affected / total).round(2)})
    impact.to_csv(TABLES / 'steel_removal_impact.csv')
    print(impact)


if __name__ == '__main__':
    main()
