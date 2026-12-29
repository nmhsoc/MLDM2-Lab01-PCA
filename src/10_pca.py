import numpy as np
import pandas as pd
from sklearn.decomposition import PCA

from common import OUTPUTS, output_folder

TASK = '2.1_Principal_Component_Analysis'
INPUTS = OUTPUTS / 'transformed' / '1.6_Data_Transformation'
TABLES = output_folder('tables', TASK)
SCORES = output_folder('transformed', TASK)


def apply_pca(name):
    data = pd.read_csv(INPUTS / f'{name}.csv')
    X = data.to_numpy()
    X = X - X.mean(axis=0)
    covariance = X.T @ X / (len(X) - 1)

    values, vectors = np.linalg.eigh(covariance)
    # eigh returns the smallest eigenvalue first.
    order = np.argsort(values)[::-1]
    values = values[order]
    vectors = vectors[:, order]

    ratio = values / values.sum()
    cumulative = np.cumsum(ratio)
    k = 1
    while cumulative[k - 1] < 0.90:
        k += 1
    scores = X @ vectors[:, :k]

    model = PCA(svd_solver='full')
    reference = model.fit_transform(X)
    np.testing.assert_allclose(values, model.explained_variance_, atol=1e-10)
    # Both directions of an eigenvector represent the same axis.
    for i in range(k):
        if scores[:, i] @ reference[:, i] < 0:
            scores[:, i] *= -1
            vectors[:, i] *= -1
    np.testing.assert_allclose(scores, reference[:, :k], atol=1e-7)

    labels = [f'PC{i + 1}' for i in range(len(values))]
    summary = pd.DataFrame({'Eigenvalue': values, 'Variance (%)': 100 * ratio,
                            'Cumulative (%)': 100 * cumulative}, index=labels)
    weights = pd.DataFrame(vectors, index=data.columns, columns=labels)
    reduced = pd.DataFrame(scores, columns=labels[:k])
    summary.to_csv(TABLES / f'{name}_components.csv', index_label='Component')
    weights.to_csv(TABLES / f'{name}_eigenvectors.csv', index_label='Feature')
    reduced.to_csv(SCORES / f'{name}_pca.csv', index=False)
    print(name, X.shape, '->', scores.shape)
    print(summary.iloc[max(0, k-2):k].round(4))


def main():
    apply_pca('steel')
    apply_pca('manufacturing')


if __name__ == '__main__':
    main()
