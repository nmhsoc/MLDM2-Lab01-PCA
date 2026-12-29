import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

from common import load_data, output_folder
from quality import steel_measurements, check_values, find_outliers

TASK = '1.3_Data_Quality_Assessment'
TABLES = output_folder('tables', TASK)
FIGURES = output_folder('figures', TASK)


def main():
    datasets = load_data()
    df_steel = datasets['Steel']
    df_manufacturing = datasets['Manufacturing']
    X_manufacturing = df_manufacturing.drop(columns='DefectStatus')
    violations = check_values(df_steel, df_manufacturing)
    violations.to_csv(TABLES / 'checks.csv')
    print(violations)

    inputs = {
        'Steel': steel_measurements(df_steel),
        'Manufacturing': X_manufacturing
    }
    result = pd.DataFrame()
    for name, frame in datasets.items():
        limits, flagged = find_outliers(inputs[name])
        limits.to_csv(TABLES / f'{name.lower()}_iqr.csv')
        result[name] = pd.Series({
            'Rows': len(frame),
            'Missing cells': frame.isna().sum().sum(),
            'Duplicate rows': frame.duplicated().sum(),
            'Flagged rows': flagged.sum(),
            'Flagged (%)': round(100 * flagged.mean(), 2)
        })
        if name == 'Steel':
            top = limits.index[:4]
            print(limits[limits['flagged'] > 0])

    result.to_csv(TABLES / 'summary.csv')
    print(result)

    fig, axes = plt.subplots(2, 2, figsize=(11, 5), layout='constrained')
    for ax, feature in zip(axes.flat, top):
        ax.boxplot(inputs['Steel'][feature], orientation="horizontal", widths=.4,
                   flierprops={'markersize': 3, 'alpha': .35, 'markeredgecolor': '#126882'})
        ax.set_title(feature)
        ax.set_yticks([])
        ax.grid(axis='x', alpha=.2)
    path = FIGURES / 'steel_boxplots.png'
    fig.savefig(path, dpi=160)
    plt.close(fig)


if __name__ == '__main__':
    main()
