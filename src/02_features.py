import pandas as pd

from common import load_data, output_folder
from quality import FAULTS, STEEL_TYPES

TASK = '1.2_Feature_Types'
TABLES = output_folder('tables', TASK)


def main():
    datasets = load_data()
    df_steel = datasets['Steel']
    df_manufacturing = datasets['Manufacturing']
    X_steel = df_steel.drop(columns=FAULTS)
    X_manufacturing = df_manufacturing.drop(columns='DefectStatus')
    print('Steel inputs:', X_steel.shape[1])
    print('Manufacturing inputs:', X_manufacturing.shape[1])
    print(X_steel[STEEL_TYPES].value_counts())
    print(df_steel[FAULTS].sum())
    print(df_manufacturing['DefectStatus'].value_counts())

    for name, frame in datasets.items():
        profile = pd.DataFrame({
            'min': frame.min(),
            'max': frame.max(),
            'nunique': frame.nunique()
        }).astype(float)
        profile.to_csv(TABLES / f'{name.lower()}_profile.csv')
        print(profile)


if __name__ == '__main__':
    main()
