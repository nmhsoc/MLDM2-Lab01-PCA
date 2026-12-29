import matplotlib.pyplot as plt
import pandas as pd

from common import OUTPUTS, output_folder

TASK = '2.2_Explained_Variance'
INPUTS = OUTPUTS / 'tables' / '2.1_Principal_Component_Analysis'
FIGURES = output_folder('figures', TASK)
TABLES = output_folder('tables', TASK)


def main():
    names = {'steel': 'Faulty Steel Plates', 'manufacturing': 'Manufacturing Defects'}
    colors = {'steel': '#126688', 'manufacturing': '#B64D22'}
    comparison = []
    for column, filename in [('Variance (%)', 'scree'), ('Cumulative (%)', 'cumulative')]:
        fig, ax = plt.subplots(figsize=(9, 4.5), layout='constrained')
        for name, title in names.items():
            data = pd.read_csv(INPUTS / f'{name}_components.csv')
            numbers = range(1, len(data) + 1)
            ax.plot(numbers, data[column], 'o-', color=colors[name], label=title, markersize=4)
            if filename == 'scree':
                # Compare the same number of components at both ends of the ranking.
                variance = data['Variance (%)']
                comparison.append([title, variance.head(2).sum(), variance.tail(2).sum()])
            else:
                k = data[data[column] >= 90].index[0] + 1
                ax.annotate(f'PC{k}', (k, data[column].iloc[k-1]), xytext=(-28, 10),
                            textcoords='offset points', color=colors[name])

        if filename == 'cumulative':
            ax.axhline(90, color='gray', linestyle='--', label='90% threshold')
            ax.set_ylim(0, 112)
            ax.set_xlabel('Number of principal components')
            ax.set_ylabel('Cumulative explained variance (%)')
        else:
            ax.set_ylim(0, 34)
            ax.set_xlabel('Principal component')
            ax.set_ylabel('Explained variance (%)')
        ax.set_xticks([1] + list(range(2, 27, 2)))
        ax.grid(axis='y', alpha=0.25)
        ax.legend(frameon=False, loc='upper right' if filename == 'scree' else 'lower right')
        fig.savefig(FIGURES / f'{filename}.png', dpi=220)
        plt.close(fig)

    table = pd.DataFrame(comparison, columns=['Dataset', 'First two (%)', 'Last two (%)'])
    table.to_csv(TABLES / 'variance_comparison.csv', index=False)
    print(table)


if __name__ == '__main__':
    main()
