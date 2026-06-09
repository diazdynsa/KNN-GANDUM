import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import pickle

# 1. Load Dataset Biji Gandum (UCI Repository)
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00236/seeds_dataset.txt"
columns = ['Area', 'Perimeter', 'Compactness', 'Length', 'Width', 'Asymmetry', 'GrooveLength', 'Class']
# Dataset ini dipisahkan oleh spasi atau tab
df = pd.read_csv(url, names=columns, sep='\s+')

# 2. Preprocessing
X = df.drop('Class', axis=1)
y = df['Class'] # 1: Kama, 2: Rosa, 3: Canadian

# Membagi data latih dan uji (80% latih, 20% uji)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Pembuatan Model KNN
# Kita gunakan k=5
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

# 4. Simpan Model untuk Flask
with open('knn_seeds_model.pkl', 'wb') as file:
    pickle.dump(knn, file)

print("Model KNN berhasil dilatih dan disimpan sebagai knn_seeds_model.pkl!")