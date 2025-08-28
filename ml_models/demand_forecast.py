from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def train_and_predict(csv_path: str = 'data/demand_sample.csv'):
    df = pd.read_csv(csv_path)
    X = df[['time_slot','stop_id']]
    y = df['expected_demand']

    pre = ColumnTransformer([
        ('cat', OneHotEncoder(handle_unknown='ignore'), ['time_slot','stop_id'])
    ])
    model = Pipeline([('pre', pre), ('lr', LinearRegression())])
    model.fit(X, y)

    # Predict next hour for each stop (toy demo)
    next_slots = pd.DataFrame({'time_slot': ['10:00','10:00','10:00'], 'stop_id': ['A','B','C']})
    preds = model.predict(next_slots)
    next_slots['predicted_demand'] = preds
    return next_slots

if __name__ == '__main__':
    print(train_and_predict())
