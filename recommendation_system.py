
# ============================================================
# SISTEMA DE RECOMENDACION DE PRODUCTOS
# Actividad formativa: GitHub Copilot - INACAP
# ============================================================

# 1. Importar las librerias necesarias
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


# 2. Cargar los datos de productos
# El archivo products.csv contiene los productos de ejemplo.

data = pd.read_csv("products.csv")


# 3. Validar los datos antes de entrenar el modelo
def validate_data(data):
    required_columns = [
        "producto",
        "precio",
        "valoracion",
        "popularidad",
        "categoria",
    ]
    missing_columns = [
        column for column in required_columns if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Faltan las columnas requeridas: " + ", ".join(missing_columns)
        )

    empty_cells = data.isna() | data.astype(str).apply(
        lambda column: column.str.strip().eq("")
    )
    if empty_cells.any().any():
        columns_with_empty_cells = empty_cells.columns[
            empty_cells.any()
        ].tolist()
        raise ValueError(
            "Hay valores vacíos en las columnas: "
            + ", ".join(columns_with_empty_cells)
        )

    numeric_columns = ["precio", "valoracion", "popularidad"]
    numeric_data = {}
    invalid_numeric_values = []

    for column in numeric_columns:
        numeric_values = pd.to_numeric(data[column], errors="coerce")
        invalid_values = data[column].notna() & numeric_values.isna()
        if invalid_values.any():
            invalid_numeric_values.append(column)
        numeric_data[column] = numeric_values

    if invalid_numeric_values:
        raise ValueError(
            "Deben ser numéricos los valores de las columnas: "
            + ", ".join(invalid_numeric_values)
        )

    invalid_ranges = []
    if (numeric_data["precio"] < 0).any():
        invalid_ranges.append("precio no puede ser negativo")
    if ((numeric_data["valoracion"] < 0) | (numeric_data["valoracion"] > 5)).any():
        invalid_ranges.append("valoracion debe estar entre 0 y 5")
    if (
        (numeric_data["popularidad"] < 0) | (numeric_data["popularidad"] > 100)
    ).any():
        invalid_ranges.append("popularidad debe estar entre 0 y 100")

    if invalid_ranges:
        raise ValueError("; ".join(invalid_ranges))


try:
    validate_data(data)
except ValueError as error:
    print(f"Error en los datos: {error}")
    raise SystemExit(1) from None

print("Catalogo de productos cargado y validado correctamente.")
print(data.head())


# 4. Preprocesamiento de datos
# Seleccionamos las caracteristicas que utilizara el modelo.P

features = data[["precio", "valoracion", "popularidad"]]

# La etiqueta corresponde a la categoria del producto.
labels = data["categoria"]


# 5. Dividir los datos en entrenamiento y prueba

X_train, X_test, y_train, y_test = train_test_split(
    features,
    labels,
    test_size=0.25,
    random_state=42,
    stratify=labels
)


# 6. Crear y entrenar el modelo KNN
# StandardScaler normaliza los valores numericos.
# KNeighborsClassifier clasifica usando los vecinos mas cercanos.

model = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=3)
)

model.fit(X_train, y_train)


# 7. Realizar predicciones

y_pred = model.predict(X_test)


# 8. Evaluar el modelo

accuracy = accuracy_score(y_test, y_pred)

print("\nRESULTADOS DEL MODELO")
print("------------------------------")
print(f"Precision del modelo: {accuracy * 100:.2f}%")


# 9. Crear una funcion de recomendacion

def recommend(product_features):

    # Convertir las caracteristicas en una tabla.
    product = pd.DataFrame(
        [product_features],
        columns=["precio", "valoracion", "popularidad"]
    )

    # Predecir la categoria mas similar.
    prediction = model.predict(product)

    return prediction[0]


# 10. Ejemplo de recomendacion

example_product = [550000, 4.5, 88]

recommended_product = recommend(example_product)

print("\nSISTEMA DE RECOMENDACION")
print("------------------------------")
print("Producto de referencia:")
print("Precio: $550.000")
print("Valoracion: 4.5")
print("Popularidad: 88")

print(f"\nCategoria recomendada: {recommended_product}")
