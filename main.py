import pandas as pd
from data_preprocessor import DataPreprocessor


def main():
    # Load data
    data = pd.read_csv('data.csv')

    # Create data preprocessor instance
    preprocessor = DataPreprocessor(data)

    # Preprocess and visualize data
    preprocessed_data = preprocessor.preprocess()
    preprocessor.visualize()

if __name__ == '__main__':
    main()
