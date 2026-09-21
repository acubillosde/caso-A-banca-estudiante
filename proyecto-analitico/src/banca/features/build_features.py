"""Feature engineering de `curated_banca.creditos_features`.

Esta es la ÚNICA definición de `feature_engineering`/`construir_matriz_features`
que debe existir en el proyecto. La usan, sin reimplementarla:

- `models.train` para construir (X, y) de entrenamiento y evaluación.
- `models.predict` para construir X sobre datos nuevos antes de puntuar.
- `notebooks/01-eda-exploratorio.ipynb` para el EDA de Sprint 1.
- `validation.checks` para el chequeo de leakage (verifica que ninguna
  columna fuera de las que devuelvas en `columnas_features` se haya
  colado).

Que entrenamiento y scoring llamen literalmente a la misma función es lo
que evita el tipo de *training/serving skew* más común en producción: un
notebook que "recuerda" transformar una columna al entrenar pero un
servicio de scoring que la olvida (o la transforma distinto) porque la
lógica vive duplicada en dos lugares.

TODO (estudiante): implementa las tres funciones de abajo siguiendo el
"Plan analítico técnico" de `caso.md` (Sprint 1: "codificación de
tipo_empleo y nivel_educativo; tratamiento de ratio_deuda_ingreso y
peor_mora_dias") y los parámetros ya definidos en `config/config.yaml`
(sección `features`). Corre `pytest tests/test_features.py -v` para
autoevaluar tu implementación contra estas mismas firmas.
"""
from __future__ import annotations

from typing import Any

import pandas as pd

TARGET = "default_90dias"

# Identificador y periodo nunca son features -- son claves, no señales
# predictivas. Se excluyen explícitamente (además de no aparecer en
# columnas_features) para que validation.checks.verificar_sin_leakage
# tenga algo concreto contra qué comparar.
COLUMNAS_NO_FEATURE = {"cliente_id", "periodo", TARGET}


def feature_engineering(data: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Aplica la codificación e imputación estándar sobre `curated_banca.creditos_features`.

    Debe ser determinista y sin estado: la misma entrada debe producir
    siempre la misma salida, y no debe "aprender" nada de los datos (los
    mapas de codificación y el valor de imputación deben venir de
    `config`, no recalcularse aquí). Eso es lo que permite llamarla
    igual en entrenamiento y en scoring de una sola fila nueva.

    Parameters
    ----------
    data:
        DataFrame crudo tal como lo devuelve `data.loader.cargar_creditos_features`.
    config:
        Diccionario de configuración (ver `banca.config.cargar_config`);
        trae los mapas de codificación y el valor de imputación en
        `config["features"]`.

    Returns
    -------
    Una copia de `data` con las columnas codificadas agregadas (no debe
    mutar `data` in place).
    """
    # TODO: usar config["features"]["columnas_categoricas"] para mapear
    # las columnas categóricas relevantes a sus versiones "_cod", e
    # imputar los nulos de la variable continua que el caso señala,
    # con el valor que ya trae config.yaml (no lo recalcules aquí).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def columnas_features(config: dict[str, Any]) -> list[str]:
    """Lista de columnas de entrada del modelo -- debe ser importable desde
    `validation.checks` y desde los tests sin duplicarla.

    Parameters
    ----------
    config:
        Diccionario de configuración.

    Returns
    -------
    Lista de nombres de columna, en el orden en que deben entrar al
    modelo.
    """
    # TODO: decide qué columnas de curated_banca.creditos_features son
    # señales de entrada legítimas (ver Sprint 1 de caso.md y la
    # política anti-leakage de Sprint 2) y devuélvelas como lista. No
    # deben aparecer las columnas de COLUMNAS_NO_FEATURE.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def construir_matriz_features(
    data: pd.DataFrame, config: dict[str, Any]
) -> tuple[pd.DataFrame, pd.Series]:
    """Devuelve (X, y) listos para entrenar/evaluar/puntuar, a partir del dataset curado.

    Debe usarse tanto por `models.train.entrenar` (con `y` real, para
    ajustar el modelo) como por `models.predict.predecir` (donde `y` se
    ignora, porque en producción no existe todavía) -- por eso siempre
    debe devolver ambos, en vez de tener una función separada para cada
    caso que pudiera divergir con el tiempo.

    Debe fallar con un `ValueError` explícito si, después de
    `feature_engineering`, alguna columna de `columnas_features` tiene
    valores nulos (típicamente por una categoría no vista en los mapas
    de codificación).
    """
    # TODO:
    # 1. Llama a feature_engineering(data, config).
    # 2. Verifica que ninguna columna de columnas_features(config) tenga
    #    nulos en el resultado -- si los tiene, levanta ValueError con un
    #    mensaje que ayude a diagnosticar por qué (ver docstring).
    # 3. Devuelve (X, y): X con solo las columnas de columnas_features,
    #    y con la columna TARGET (o una Series vacía si TARGET no está
    #    presente en `data`, como pasará al puntuar datos de producción).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
