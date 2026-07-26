import pandas as pd
import numpy as np
import pickle
import os
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Menentukan folder pengerjaan
base_dir = os.path.dirname(__file__) if os.path.dirname(__file__) else "."
csv_path = os.path.join(base_dir, 'dataset_hp_indo.csv')

print("🔄 Membuka dataset...")
df = pd.read_csv(csv_path)

print("🔄 Menyiapkan data training...")
X = df.drop(columns=['Harga_IDR'])
y = df['Harga_IDR']

categorical_features = ['Merek', 'Tipe_Kelas']
numerical_features = ['RAM', 'ROM', 'Ukuran_Layar', 'Kamera', 'Baterai', 'Tahun_Rilis']

preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore'), categorical_features)
    ],
    remainder='passthrough'
)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("🔄 Membuat Pipeline...")
model = Pipeline([
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1))
])

print("🔄 Melatih model Random Forest...")
model.fit(X_train, y_train)

print("🔄 Mengevaluasi performa model...")
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("🔄 Melakukan 5-Fold Cross-Validation...")
cv_scores = cross_val_score(model, X, y, cv=5, scoring='r2', n_jobs=-1)

eval_metrics = {
    'R2': f'{r2:.4f}',
    'MAE': f'{mae:,.0f}'.replace(',', '.'),
    'RMSE': f'{rmse:,.0f}'.replace(',', '.'),
    'CV_R2_mean': f'{cv_scores.mean():.4f}',
    'CV_R2_std': f'{cv_scores.std():.4f}'
}

print("=========================================")
print(f"R2 Score    : {eval_metrics['R2']}")
print(f"MAE         : Rp {eval_metrics['MAE']}")
print(f"RMSE        : Rp {eval_metrics['RMSE']}")
print(f"CV R2 Mean  : {eval_metrics['CV_R2_mean']}")
print("=========================================")

model_path = os.path.join(base_dir, 'model.pkl')
metrics_path = os.path.join(base_dir, 'eval_metrics.pkl')

print(f"🔄 Menyimpan model ke {model_path}...")
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print(f"🔄 Menyimpan metrik evaluasi ke {metrics_path}...")
with open(metrics_path, 'wb') as f:
    pickle.dump(eval_metrics, f)

print("✅ Selesai! Model dan metrik berhasil disimpan.")
