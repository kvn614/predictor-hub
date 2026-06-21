import pandas as pd
import numpy as np


class DataPreprocessor:
    def __init__(self, data_path):
        self.data_path = data_path
        self.data = None

    def load_data(self):
        try:
            self.data = pd.read_csv(self.data_path)
        except Exception as e:
            print(f"Error loading data: {e}")

    def handle_missing_values(self):
        if self.data is not None:
            self.data.fillna(self.data.mean(), inplace=True)

    def scale_data(self):
        if self.data is not None:
            scaled_data = (self.data - self.data.mean()) / self.data.std()
            return scaled_data
        else:
            return None
