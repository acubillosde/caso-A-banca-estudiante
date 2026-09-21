"""Inferencia: carga un modelo ya entrenado y puntúa datos nuevos.

Esta es la función que consumirá el servicio de BentoML en el lab de
serving (`04-stack-tecnico`): recibe un DataFrame con las columnas
crudas de `curated_banca.creditos_features` (sin `default_90dias`, que
en producción todavía no existe) y debe devolver la probabilidad de
default.

Debe usar `features.build_features.construir_matriz_features` -- la
MISMA función que `models.train` usa para entrenar -- para que la
transformación de una fila nueva en producción sea exactamente la que
el modelo vio al entrenar. Esta es la garantía anti-*skew* central del
paquete: si `build_features` cambiara solo para scoring (o solo para
entrenamiento), un cliente podría recibir una probabilidad calculada
con una lógica distinta a la que el modelo aprendió.

TODO (estudiante): implementa `cargar_modelo` y `predecir`. Corre
`pytest tests/test_models.py -v` para autoevaluar tu implementación.
"""
from __future__ import annotations

from typing import Any

import mlflow.sklearn
import pandas as pd

from banca.features.build_features import construir_matriz_features


def cargar_modelo(nombre_registro: str, alias_o_version: str = "campeon", tracking_uri: str | None = None):
    """Carga un modelo del MLflow Model Registry por alias (ej. "campeon") o versión.

    Debe aceptar tanto un alias (URI `models:/<nombre>@<alias>`) como un
    número de versión (URI `models:/<nombre>/<version>`) -- útil para
    reproducir el scoring de una versión específica durante una
    auditoría.
    """
    # TODO: si se da tracking_uri, configúralo; construye la URI correcta
    # según si alias_o_version es un número (versión) o un texto (alias),
    # y cárgala con mlflow.sklearn.load_model.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def predecir(modelo, data: pd.DataFrame, config: dict[str, Any]) -> pd.DataFrame:
    """Puntúa `data` con `modelo` y devuelve `cliente_id`/`periodo` + probabilidad.

    `data` debe traer las mismas columnas crudas que
    `curated_banca.creditos_features` (típicamente el resultado de
    `data.loader.cargar_creditos_features` sobre el periodo más reciente).

    Returns
    -------
    Un DataFrame con las columnas `cliente_id`, `periodo` y
    `probabilidad_default`.
    """
    # TODO: construye X con construir_matriz_features (ignora la y que
    # devuelve, en producción no existe), puntúa con modelo.predict_proba,
    # y arma el DataFrame de salida con cliente_id/periodo + la
    # probabilidad de la clase positiva.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
