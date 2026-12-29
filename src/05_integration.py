import pandas as pd

from common import load_data, output_folder

TASK = '1.5_Data_Integration'
TABLES = output_folder('tables', TASK)


def main():
    data = load_data()
    steel = data['Steel'].columns
    manufacturing = data['Manufacturing'].columns
    fields = pd.DataFrame({
        'Steel': pd.Series(steel),
        'Manufacturing': pd.Series(manufacturing)
    })
    # Columns displayed side by side are not matched pairs.
    fields.to_csv(TABLES / 'integration_fields.csv', index=False)
    print(fields.count())
    shared = steel.intersection(manufacturing)
    print('Exact column name matches:', len(shared), shared.tolist())


if __name__ == '__main__':
    main()
