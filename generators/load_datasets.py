import kagglehub
import pandas as pd

dataset_path = kagglehub.dataset_download('jaderz/hospital-beds-management')

import os

datasets = [(file.split('.')[0],  pd.read_csv(os.path.join(dataset_path, file))) for _, _, files in os.walk(dataset_path) for file in files]

for filename, dataset in datasets:
    dataset.to_csv(f'{filename}.csv', index=False)
