import matplotlib.pyplot as plt
import pandas as pd

from common import OUTPUTS, load_data, output_folder
from quality import FAULTS, one_category

TASK = '2.4_Two_Dimensional_Visualization'
PCA = '2.1_Principal_Component_Analysis'
FIGURES = output_folder('figures', TASK)


def plot_classes(name, labels, colors):
    scores = pd.read_csv(OUTPUTS / 'transformed' / PCA / f'{name}_pca.csv')
    components = pd.read_csv(OUTPUTS / 'tables' / PCA / f'{name}_components.csv')
    variance = components['Variance (%)']
    if len(scores) != len(labels) or labels.isna().any():
        raise ValueError('Check the PCA rows and class labels.')

    if name == 'steel':
        fig, axes = plt.subplots(1, 2, figsize=(12, 5), layout='constrained')
        axes[0].set_title('All samples')
        axes[1].set_title('Detail of the main group')
        axes[1].set_xlim(-5, 12)
        axes[1].set_ylim(-6, 6)
    else:
        fig, ax = plt.subplots(figsize=(9, 5), layout='constrained')
        axes = [ax]

    for ax in axes:
        ax.set_axisbelow(True)
        ax.grid(alpha=0.18)
        # Draw larger classes first so smaller groups remain visible.
        for label, color in colors.items():
            group = scores[labels == label]
            ax.scatter(group.PC1, group.PC2, s=14, color=color, alpha=0.58,
                       linewidths=0, label=f'{label} ({len(group)})')

        ax.set_xlabel(f'PC1 ({variance.iloc[0]:.2f}%)')
        ax.set_ylabel(f'PC2 ({variance.iloc[1]:.2f}%)')
    axes[-1].legend(loc='center left', bbox_to_anchor=(1, 0.5), frameon=False,
              title='Class (samples)', markerscale=2)
    fig.savefig(FIGURES / f'{name}_2d.png', dpi=220)
    plt.close(fig)
    print(scores[['PC1', 'PC2']].groupby(labels).median().round(2))


def main():
    data = load_data()
    faults = data['Steel'][FAULTS]
    if not one_category(faults).all():
        raise ValueError('Expected one fault type per row.')
    steel = faults.idxmax(axis=1)
    status = data['Manufacturing']['DefectStatus']
    manufacturing = status.map({0: 'Low defects', 1: 'High defects'})
    plot_classes('steel', steel, {
        'Other_Faults': '#8491a1', 'Bumps': '#1659ac', 'K_Scatch': '#d44c11',
        'Z_Scratch': '#008567', 'Pastry': '#8538ac', 'Stains': '#da9600',
        'Dirtiness': '#d31266'
    })
    plot_classes('manufacturing', manufacturing, {
        'High defects': '#17689f', 'Low defects': '#d4510f'
    })


if __name__ == '__main__':
    main()
