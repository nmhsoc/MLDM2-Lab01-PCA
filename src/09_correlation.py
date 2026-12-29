import matplotlib.pyplot as plt
import pandas as pd

from common import load_data, output_folder
from quality import FAULTS, STEEL_TYPES

TASK = '1.9_Correlation_Analysis'
TABLES = output_folder('tables', TASK)
FIGURES = output_folder('figures', TASK)


def rank_pairs(matrix):
    pairs = []
    # Use one triangle to skip self-correlations and repeated pairs.
    for i in range(len(matrix)):
        for j in range(i + 1, len(matrix)):
            r = matrix.iloc[i, j]
            pairs.append([matrix.columns[i], matrix.columns[j], r, abs(r)])

    table = pd.DataFrame(pairs, columns=['Feature 1', 'Feature 2', 'r', 'Absolute r'])
    return table.sort_values('Absolute r', ascending=False)


def draw_heatmap(matrix, name, title):
    fig, ax = plt.subplots(figsize=(12, 10), layout='constrained')
    # Use the same scale for both datasets to keep weak correlations visible as near-white.
    image = ax.imshow(matrix, cmap='RdBu_r', vmin=-1, vmax=1)
    positions = range(len(matrix))
    ax.set_xticks(positions, matrix.columns, rotation=60, ha='right', rotation_mode='anchor')
    ax.set_yticks(positions, matrix.columns)
    ax.set_title(title, fontsize=17, pad=16)
    fig.colorbar(image, ax=ax, shrink=0.8, label='Pearson correlation (r)')
    fig.savefig(FIGURES / f'{name}_heatmap.png', dpi=200)
    plt.close(fig)


def main():
    data = load_data()
    steel = data['Steel'].drop(columns=FAULTS + STEEL_TYPES)
    manufacturing = data['Manufacturing'].drop(columns='DefectStatus')
    inputs = {'steel': steel, 'manufacturing': manufacturing}
    titles = {'steel': 'Faulty Steel Plates', 'manufacturing': 'Manufacturing Defects'}

    for name, features in inputs.items():
        matrix = features.corr()
        ranking = rank_pairs(matrix)
        ranking.to_csv(TABLES / f'{name}_pairs.csv', index=False)
        print(name, len(ranking), 'pairs')
        print(ranking.head(3).to_string(index=False, float_format='%.8f'))
        draw_heatmap(matrix, name, titles[name])

    print('Median vertical span:', (steel['Y_Maximum'] - steel['Y_Minimum']).median())
    print('Range of Y_Minimum:', steel['Y_Minimum'].max() - steel['Y_Minimum'].min())


if __name__ == '__main__':
    main()
