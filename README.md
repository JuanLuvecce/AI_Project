# Proyecto de IA: Sistema de clasificación y recomendación de productos

**Actividad:** GitHub Copilot – INACAP  
**Repositorio:** `JuanLuvecce/AI_Project`  
**Lenguaje:** Python 3.12  
**Modelo:** K vecinos más cercanos (KNN)

## 1. Descripción del proyecto

Este proyecto implementa un ejercicio introductorio de aprendizaje automático aplicado a un catálogo de productos. Utiliza atributos numéricos (precio, valoración y popularidad) para entrenar un clasificador KNN que predice la categoría de un producto de ejemplo.

El catálogo de demostración contiene 20 registros distribuidos en las categorías Notebook, Smartphone, Audífonos y Monitor. Los datos son de ejemplo y no representan ventas reales ni preferencias de clientes reales.

> **Alcance:** aunque el ejercicio se presenta como un sistema de recomendación, la implementación actual predice una categoría mediante `KNeighborsClassifier`. No calcula una lista ordenada de productos similares ni recomienda artículos individuales.

## 2. Objetivos

- Cargar y revisar los datos de un catálogo CSV mediante pandas.
- Preparar las características numéricas para el algoritmo.
- Entrenar un clasificador basado en K vecinos más cercanos.
- Evaluar el modelo con un conjunto de prueba.
- Predecir la categoría de un producto de ejemplo.
- Documentar el uso de GitHub Copilot durante la revisión y mejora del código.

## 3. Estructura de archivos

```text
AI_Project/
├── .gitignore
├── README.md
├── recommendation_system.py
├── products.csv
├── requirements.txt
└── evidencias/
    ├── 06_python_31210_verificado.png
    ├── 08_dependencias_instaladas.png
    ├── 18_codigo_recommendation_system.webp
    ├── 27_remote_github_verificado.webp
    ├── 31_github_copilot_validacion_datos.webp
    └── 32_ejecucion_tras_validacion_copilot.webp
```

El entorno virtual `.venv/` es local y está excluido del seguimiento de Git mediante `.gitignore`.

## 4. Datos utilizados

El archivo `products.csv` contiene las columnas siguientes:

| Columna | Descripción |
|---|---|
| `producto` | Nombre del producto. |
| `precio` | Precio de ejemplo del producto. |
| `valoracion` | Valoración numérica de ejemplo, en escala de 0 a 5. |
| `popularidad` | Indicador de popularidad de ejemplo, de 0 a 100. |
| `categoria` | Categoría utilizada como etiqueta del modelo. |

Los valores son sintéticos y se utilizan exclusivamente para demostrar el flujo del ejercicio.

## 5. Tecnologías y librerías

- **Python 3.12:** lenguaje utilizado para desarrollar el programa.
- **pandas:** lectura y manipulación del catálogo CSV.
- **scikit-learn:** preparación, entrenamiento y evaluación del modelo KNN.
- **StandardScaler:** estandarización de las características numéricas.
- **train_test_split:** división de los datos en conjuntos de entrenamiento y prueba.
- **KNeighborsClassifier:** clasificación por vecinos más cercanos.
- **accuracy_score:** cálculo de la exactitud sobre el conjunto de prueba.

Las dependencias están declaradas en `requirements.txt`.

## 6. Funcionamiento del programa

El archivo `recommendation_system.py` realiza las siguientes etapas:

1. Importa las librerías necesarias.
2. Carga `products.csv` mediante pandas.
3. Ejecuta `validate_data(data)` para verificar las columnas requeridas, la presencia de valores vacíos y los rangos válidos de los datos.
4. Selecciona `precio`, `valoracion` y `popularidad` como características de entrada (`features`).
5. Utiliza `categoria` como etiqueta (`labels`).
6. Divide los datos mediante `train_test_split`, reservando el 25 % para prueba y utilizando `random_state=42`.
7. Crea una tubería con `StandardScaler` y `KNeighborsClassifier(n_neighbors=3)`.
8. Entrena el modelo con `fit()` y obtiene predicciones con `predict()`.
9. Calcula la exactitud mediante `accuracy_score`.
10. Ejecuta la función `recommend()` para predecir la categoría de un producto de ejemplo.

### Flujo resumido

```text
products.csv
    ↓
Carga con pandas
    ↓
Validación de datos
    ↓
Selección de características y etiqueta
    ↓
División entrenamiento / prueba
    ↓
Estandarización + KNN
    ↓
Entrenamiento y predicción
    ↓
Evaluación y categoría predicha
```

## 7. Instalación y ejecución en Windows

Abrir una terminal en la carpeta del repositorio y ejecutar:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python recommendation_system.py
```

Cuando el entorno virtual esté activado, la terminal mostrará el prefijo `(.venv)`. Para salir del entorno virtual se puede utilizar `deactivate`.

## 8. Prueba realizada y resultados

Se ejecutó el programa desde Visual Studio Code con el catálogo de ejemplo. La salida observada indicó:

- Catálogo de productos cargado y validado correctamente.
- Exactitud informada por el modelo: **80,00 %**.
- Producto de referencia: precio `$550.000`, valoración `4.5` y popularidad `88`.
- Categoría predicha: **Notebook**.

La exactitud corresponde a una única división de entrenamiento y prueba de un conjunto pequeño (20 registros, 5 en prueba). Por eso el 80 % es un resultado demostrativo de esta ejecución, no una estimación robusta del rendimiento en datos reales.

## 9. Uso de GitHub Copilot

Se utilizó GitHub Copilot Chat para revisar `recommendation_system.py` y solicitar una función de validación de datos. Copilot informó que agregó `validate_data(data)` para comprobar columnas requeridas, valores vacíos y rangos de precio, valoración y popularidad. Posteriormente se ejecutó nuevamente el programa y la salida confirmó que el catálogo fue cargado y validado correctamente.

La interacción y la ejecución posterior se documentan en las capturas incorporadas a la carpeta `evidencias/`.

## 10. Evidencias del procedimiento

Las imágenes siguientes registran etapas del trabajo. La carpeta `evidencias/` incluye el conjunto de capturas y `INDICE_EVIDENCIAS.md` contiene su descripción.

### Configuración de Python y dependencias

![Python 3.12.10 verificado](evidencias/06_python_31210_verificado.png)

![Instalación de dependencias](evidencias/08_dependencias_instaladas.png)

### Código del proyecto

![Código Python del sistema](evidencias/18_codigo_recommendation_system.webp)

### Repositorio remoto

![Conexión de Git con GitHub](evidencias/27_remote_github_verificado.webp)

### Uso de Copilot y ejecución final

![Copilot agrega validación de datos](evidencias/31_github_copilot_validacion_datos.webp)

![Ejecución posterior a la validación](evidencias/32_ejecucion_tras_validacion_copilot.webp)

## 11. Conclusión

El ejercicio permitió construir y ejecutar un clasificador introductorio con KNN, utilizar pandas para leer datos tabulares, aplicar estandarización a variables numéricas y evaluar una predicción. También se utilizó GitHub Copilot como apoyo para revisar el código y agregar validaciones al catálogo.

El proyecto cumple una finalidad académica y demostrativa. Para utilizarlo en un entorno real sería necesario ampliar y obtener datos representativos, medir el rendimiento con validación más robusta y desarrollar un método de recomendación de productos individuales si ese fuera el objetivo funcional.

## 12. Referencias

- GitHub Copilot Docs: https://docs.github.com/en/copilot
- Getting Started with GitHub Copilot: https://docs.github.com/en/copilot/getting-started-with-github-copilot
- scikit-learn, vecinos más cercanos: https://scikit-learn.org/stable/modules/neighbors.html
- scikit-learn, evaluación de clasificación: https://scikit-learn.org/stable/modules/model_evaluation.html
- pandas: https://pandas.pydata.org/docs/
