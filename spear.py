import pandas as pd
#keras imports
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
#preprocessing sklearn
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder ,MinMaxScaler

df = pd.read_csv('metadata.csv')
df = df.head() 
print(df)
