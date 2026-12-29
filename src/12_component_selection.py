import numpy as np
import pandas as pd

from common import OUTPUTS, output_folder

INPUTS = OUTPUTS / 'transformed' / '1.6_Data_Transformation'
PCA = OUTPUTS / 'tables' / '2.1_Principal_Component_Analysis'
TABLES = output_folder('tables', '2.3_Component_Selection')


def main():
    results = []
    for name in ['steel', 'manufacturing']:
        data = pd.read_csv(INPUTS / f'{name}.csv')
        vectors = pd.read_csv(PCA / f'{name}_eigenvectors.csv', index_col='Feature')
        components = pd.read_csv(PCA / f'{name}_components.csv')
        X = data.to_numpy()
        mean = X.mean(axis=0)
        dimensions = X.shape[1]

        for k in range(1, dimensions + 1):
            W = vectors.loc[data.columns].iloc[:, :k].to_numpy()
            scores = (X - mean) @ W
            reconstructed = scores @ W.T + mean
            mse = np.mean((X - reconstructed) ** 2)
            retained = components['Cumulative (%)'].iloc[k - 1]
            reduction = 100 * (dimensions - k) / dimensions

            # Each standardized feature has unit variance, so MSE equals the lost fraction.
            np.testing.assert_allclose(mse, 1 - retained / 100, atol=1e-10)
            results.append([name, k, reduction, retained, mse])

    columns = ['Dataset', 'PCs', 'Reduction (%)', 'Retained (%)', 'MSE']
    table = pd.DataFrame(results, columns=columns)
    table.to_csv(TABLES / 'component_selection.csv', index=False)
    print(table.round(4).to_string(index=False))


if __name__ == '__main__':
    main()
