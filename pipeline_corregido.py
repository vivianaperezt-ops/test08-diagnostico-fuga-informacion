# TEST 8 — Caso deliberadamente defectuoso para AUDITAR, NO adoptar como solución.
# Consigna: identifique al menos tres riesgos e implemente correcciones verificables.
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('datos_vigas_test08.csv')
X = df[['L_m','b_m','h_m','E_Pa','P_N']].to_numpy()
y = df['delta_mm'].to_numpy()
# ALERTA: identificar orden de transformación y unidad de partición.

# Separar las vigas, no las filas
beam_ids = df['beam_id'].unique()

ids_trainval, ids_test = train_test_split(
    beam_ids, test_size=3, random_state=7
)

ids_train, ids_val = train_test_split(
    ids_trainval, test_size=2, random_state=7
)

# Identificar los registros de cada grupo
train_mask = df['beam_id'].isin(ids_train).to_numpy()
val_mask = df['beam_id'].isin(ids_val).to_numpy()
test_mask = df['beam_id'].isin(ids_test).to_numpy()

# Separar variables de entrada y resultados
X_train_raw = X[train_mask]
X_val_raw = X[val_mask]
X_test_raw = X[test_mask]

y_train = y[train_mask]
y_val = y[val_mask]
y_test = y[test_mask]

# Ajustar el escalador solamente con entrenamiento
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train_raw)
X_val = scaler.transform(X_val_raw)
X_test = scaler.transform(X_test_raw)

# Comprobar que las vigas no se repitan
assert set(ids_train).isdisjoint(set(ids_val))
assert set(ids_train).isdisjoint(set(ids_test))
assert set(ids_val).isdisjoint(set(ids_test))

print("Vigas de entrenamiento:", ids_train)
print("Vigas de validación:", ids_val)
print("Vigas de prueba:", ids_test)

print("Registros TRAIN:", len(y_train))
print("Registros VALIDATION:", len(y_val))
print("Registros TEST:", len(y_test))

print("¡Comprobación correcta: no hay vigas repetidas!")

# ==========================================
# REFERENCIA FISICA: EULER-BERNOULLI
# Viga en voladizo con carga puntual
# ==========================================

# Hipotesis:
# - Viga prismatica y seccion rectangular
# - Material elastico, homogeneo e isotropo
# - Pequenas deformaciones
# - Empotramiento en un extremo
# - Carga puntual en el extremo libre
# - Se desprecia la deformacion por cortante

# Momento de inercia de la seccion rectangular (m4)
df['I_m4'] = df['b_m'] * df['h_m']**3 / 12

# Flecha teorica en metros, convertida a milimetros
df['delta_EB_mm'] = (
    df['P_N'] * df['L_m']**3
    / (3 * df['E_Pa'] * df['I_m4'])
) * 1000

# Diferencia absoluta entre ambas flechas (mm)
df['error_absoluto_mm'] = (
    df['delta_mm'] - df['delta_EB_mm']
).abs()

# Calcular error absoluto medio
error_medio = df['error_absoluto_mm'].mean()

print("\nREFERENCIA FISICA EULER-BERNOULLI")
print(df[['beam_id', 'case_id', 'delta_mm',
          'delta_EB_mm', 'error_absoluto_mm']].head(10))

print("\nError absoluto medio (mm):", error_medio)

# Guardar resultados reproducibles
df.to_csv('resultados_referencia_fisica.csv', index=False)

print("\nResultados fisicos guardados correctamente.")


