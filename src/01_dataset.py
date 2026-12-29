import pandas as pd

from common import load_data, output_folder

TASK = '1.1_Dataset_Description'
TABLES = output_folder('tables', TASK)


def main():
    datasets = load_data()
    overview = []
    for name, frame in datasets.items():
        rows, columns = frame.shape
        overview.append([name, rows, columns])
        print(name, frame.shape)
        print(frame.head(2).to_string())

    summary = pd.DataFrame(overview, columns=['Dataset', 'Rows', 'Columns'])
    summary.to_csv(TABLES / 'dataset_overview.csv', index=False)


if __name__ == '__main__':
    main()
