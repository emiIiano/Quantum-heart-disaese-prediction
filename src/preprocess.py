from sklearn.model_selection import train_test_split
import pandas as pd
# Load the file into a DataFrame
df = pd.read_csv('data/heart.csv')

#defining columns

df.columns = [
    'age','sex','chest_pain_type','resting_bp','cholesterol',
    'fasting_blood_sugar','resting_ecg','max_heart_rate',
    'exercise_induced_angina','old_peak','slope','ca','thal','target'
]

#splitting target into bool, 
df['target'] = df['target'].apply(lambda x: 0 if x == 0 else 1)


# split into x and y
data_inputs = df.drop('target', axis=1)
data_output = df['target']

X_train, X_test, y_train, y_test = train_test_split(data_inputs,data_output,test_size = 0.2, random_state= 0)


print(df.head())