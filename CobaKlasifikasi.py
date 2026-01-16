import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix


df = pd.read_csv("cities_air_quality_water_pollution.18-10-2021 (1).csv")


df.columns = df.columns.str.replace('"', '').str.strip()
print("Nama kolom sekarang:", df.columns.tolist()) 

df['Status_Udara'] = df['AirQuality'].apply(lambda x: 1 if x > 80 else 0)

X = df[['WaterPollution']]
y = df['Status_Udara']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
akurasi = accuracy_score(y_test, y_pred)
print(f"Akurasi Model Tebak Kualitas Udara: {akurasi:.2f}")

sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt='d', cmap='Blues')
plt.title("Confusion Matrix (0=Kotor, 1=Bersih)")
plt.xlabel("Tebakan AI")
plt.ylabel("Kenyataan")
plt.show()