import pandas as pd

STEEL_TYPES = ['TypeOfSteel_A300', 'TypeOfSteel_A400']
FAULTS = ['Pastry', 'Z_Scratch', 'K_Scatch', 'Stains', 'Dirtiness', 'Bumps', 'Other_Faults']


def steel_measurements(steel):
    # Outside_Global_Index has only three levels: 0, 0.5 and 1.
    excluded = FAULTS + STEEL_TYPES + ['Outside_Global_Index']
    return steel.drop(columns=excluded)


def one_category(frame):
    binary = frame.isin([0, 1]).all(axis=1)
    one_label = frame.sum(axis=1) == 1
    return binary & one_label


def check_values(steel, manufacturing):
    inputs = manufacturing.drop(columns="DefectStatus")
    rates = manufacturing[['DefectRate', 'DowntimePercentage', 'StockoutRate']]
    return pd.Series({
        'Reversed X limits': (steel.X_Minimum > steel.X_Maximum).sum(),
        'Reversed Y limits': (steel.Y_Minimum > steel.Y_Maximum).sum(),
        'Reversed brightness limits': (steel.Minimum_of_Luminosity > steel.Maximum_of_Luminosity).sum(),
        'Invalid steel type': (~one_category(steel[STEEL_TYPES])).sum(),
        'Invalid fault label': (~one_category(steel[FAULTS])).sum(),
        'Negative manufacturing inputs': (inputs < 0).any(axis=1).sum(),
        'Rates outside 0–100': ((rates < 0) | (rates > 100)).any(axis=1).sum(),
        'Invalid defect status': (~manufacturing.DefectStatus.isin([0, 1])).sum(),
    }, name='Rows failing each check')


def find_outliers(frame):
    q1 = frame.quantile(0.25)
    q3 = frame.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    flags = (frame < lower) | (frame > upper)
    table = pd.DataFrame({'lower': lower, 'upper': upper, 'flagged': flags.sum()})
    table = table.sort_values('flagged', ascending=False)

    # A row may exceed several limits. Count it only once.
    flagged_rows = flags.any(axis=1)
    return table, flagged_rows
