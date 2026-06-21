from data_preprocessor import DataPreprocessor
import pandas as pd


def main):
    data_path = 'data.csv'
    preprocessor = DataPreprocessor(data_path)
    preprocessor.load_data()
    preprocessor.handle_missing_values()
    scaled_data = preprocessor.scale_data()
    print(scaled_data.head())

if __name__ == '__main__':
    main())