from common import load_data, output_folder
from quality import FAULTS, one_category

TASK = '1.7_Target_Variables'
TABLES = output_folder('tables', TASK)


def main():
    data = load_data()
    faults = data['Steel'][FAULTS]
    status = data['Manufacturing']['DefectStatus']

    if not one_category(faults).all():
        raise ValueError('Each steel record must have exactly one fault type.')
    if not status.isin([0, 1]).all():
        raise ValueError('DefectStatus must be 0 or 1.')

    # Each row has one 1, so its column name gives the fault type.
    steel_labels = faults.idxmax(axis=1)
    manufacturing_labels = status.map({0: 'Low defects', 1: 'High defects'})

    labels = {'steel': steel_labels, 'manufacturing': manufacturing_labels}
    for name, target in labels.items():
        counts = target.value_counts()
        table = counts.to_frame('Samples')
        table['Percentage'] = (100 * counts / len(target)).round(2)
        print(name)
        print(table)
        table.to_csv(TABLES / f'{name}_targets.csv', index_label='Class')


if __name__ == '__main__':
    main()
