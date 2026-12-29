from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / 'outputs'


def output_folder(category, task):
    folder = OUTPUTS / category / task
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def load_data():
    data = ROOT / 'datasets'
    return {
        'Steel': pd.read_csv(data / 'faults.csv'),
        'Manufacturing': pd.read_csv(data / 'manufacturing_defect_dataset.csv'),
    }
