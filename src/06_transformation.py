import pandas as pd

from common import load_data, output_folder
from quality import FAULTS

TASK = '1.6_Data_Transformation'
TABLES = output_folder('tables', TASK)


def main():
    data = load_data()
    steel = data['Steel']
    manufacturing = data['Manufacturing']

    # A300 and A400 encode the same choice. Keep A300 to avoid counting it twice.
    if not (steel['TypeOfSteel_A300'] + steel['TypeOfSteel_A400'] == 1).all():
        raise ValueError('Check the steel type columns before dropping A400.')

    inputs = {
        'Steel': steel.drop(columns=FAULTS + ['TypeOfSteel_A400']),
        'Manufacturing': manufacturing.drop(columns='DefectStatus')
    }

    folder = output_folder('transformed', TASK)

    for name, features in inputs.items():
        mean = features.mean()
        std = features.std(ddof=0)
        if (std == 0).any():
            raise ValueError('Check for constant features in ' + name)

        scaled = (features - mean) / std
        summary = pd.DataFrame({
            'Mean before': mean,
            'SD before': std,
            'Mean after': scaled.mean(),
            'SD after': scaled.std(ddof=0)
        })

        scaled.to_csv(folder / f'{name.lower()}.csv', index=False)
        summary.to_csv(TABLES / f'{name.lower()}_scaling.csv')
        print(name, scaled.shape)
        print(summary.round(3))


if __name__ == '__main__':
    main()
