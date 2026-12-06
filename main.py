import time
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from core import analisis_tiket

# 1. Membaca dataset
data = pd.read_csv("data_set/keluhan.csv")

# 2. Memisahkan teks keluhan dan kategori
X = data["keluhan"]
y = data["kategori"]

# 3. Membagi data untuk pelatihan dan pengujian
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.4, random_state=42, stratify=y
)

# 4. Membuat model klasifikasi
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

# 5. Melatih model
model.fit(X_train, y_train)

# 6. Menguji model
prediksi = model.predict(X_test)

print("HASIL KLASIFIKASI KELUHAN")
print("Akurasi:", accuracy_score(y_test, prediksi))
print(classification_report(y_test, prediksi, zero_division=0))

# 7. Mencoba keluhan baru
keluhan_baru = [
    "Lampu ruang bersama mati",
    "Sampah berserakan di lantai",
    "Kunci toilet rusak",
    "Kabel stop kontak di ruang bersama terkelupas dan mengeluarkan percikan api"
]

hasil = model.predict(keluhan_baru)

print("\nHASIL PREDIKSI KELUHAN BARU")

for teks, kategori in zip(keluhan_baru, hasil):
    print(f"Keluhan: {teks}")
    print(f"Kategori: {kategori}")
    print("-" * 40)

print("\nHASIL ANALISIS DETAIL GEMINI (KELUHAN BARU)")
for teks, kategori_nb in zip(keluhan_baru, hasil):
    detail = analisis_tiket(teks)
    print(f"Keluhan: {teks}")
    print(f"Kategori (Naive Bayes): {kategori_nb}")
    print(f"Detail (Gemini): {detail}")
    print("-" * 40)
    time.sleep(1)