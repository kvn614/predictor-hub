import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


class DataPreprocessor:
    def __init__(self, data):
        self.data = data

    def preprocess(self):
        # Perform data preprocessing tasks
        self.data.dropna(inplace=True)
        return self.data

    def visualize(self):
        # Perform data visualization tasks
        plt.plot(self.data)
        plt.show()
