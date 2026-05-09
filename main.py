# Import necessary libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load the dataset
def load_data(file_path):
    return pd.read_csv(file_path)

# Train a model
def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    return accuracy_score(y_test, y_pred)

# Main function
if __name__ == '__main__':
    data = load_data('data.csv')
    accuracy = train_model(data.drop('target', axis=1), data['target'])
    print(f'Model accuracy: {accuracy:.3f}')