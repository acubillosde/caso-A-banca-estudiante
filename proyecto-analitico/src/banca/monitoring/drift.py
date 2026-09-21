"""Wrapper de Evidently AI para el reporte de drift de `curated_banca.creditos_features`.

`validation.checks.verificar_psi` calcula PSI a mano -- es lo que un
data scientist corre en el notebook de Sprint 1 para *entender* el
drift, variable por variable. Este módulo debe envolver la misma
pregunta ("¿cambió la distribución de mi conjunto de entrada?") con
Evidently para producir un reporte estándar que:

- Un DAG de Airflow puede invocar sin depender de la implementación
  manual de PSI (Evidently trae sus propios tests estadísticos por tipo
  de columna).
- Se puede guardar como HTML/JSON para el "runbook de monitoreo de
  drift con umbral y responsable de acción" que el caso pide como
  entregable de Sprint 2.

Es la pieza de Nivel 3 (CI/CD/CT) del proyecto: Nivel 1 mide drift a
mano en un notebook cuando alguien se acuerda de correrlo; Nivel 3 lo
mide automáticamente en cada ciclo y puede disparar el reentrenamiento
él mismo (ver `pipelines/dag_reentrenamiento.py`).

TODO (estudiante): implementa las tres funciones de abajo. Revisa la
documentación de `evidently` (clase `Report`, preset `DataDriftPreset`)
para la forma exacta del reporte y de `reporte.as_dict()`.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
from evidently.metric_preset import DataDriftPreset
from evidently.report import Report

from banca.features.build_features import columnas_features, feature_engineering


def generar_reporte_drift(
    df_referencia: pd.DataFrame,
    df_actual: pd.DataFrame,
    config: dict[str, Any],
) -> Report:
    """Corre `DataDriftPreset` de Evidently sobre las columnas de features del modelo.

    Debe recibir los DataFrames crudos de `curated_banca` y aplicar
    `feature_engineering` antes de comparar -- igual que `verificar_psi`
    -- para que la pregunta sea exactamente la misma que esa función
    responde a mano: ¿cambiaron las variables que el modelo usa como
    entrada?, no "cambió algo en la tabla" en general.
    """
    # TODO: aplica feature_engineering a ambos DataFrames, construye un
    # Report(metrics=[DataDriftPreset()]) y córrelo (reporte.run(...))
    # limitado a las columnas de columnas_features(config).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar_drift(
    df_referencia: pd.DataFrame,
    df_actual: pd.DataFrame,
    config: dict[str, Any],
) -> dict[str, Any]:
    """Corre el reporte y lo reduce a lo que el pipeline necesita para decidir.

    Debe devolver la proporción de columnas con drift detectado
    (`share_of_drifted_columns`, tal como lo calcula Evidently) y si esa
    proporción supera `config["monitoreo"]["drift_share_umbral"]`.

    Returns
    -------
    Diccionario con, al menos: `share_of_drifted_columns`,
    `dataset_drift_detectado`, `umbral`, `alerta_disparada` (bool) y
    `reporte` (el objeto `Report` de Evidently, para poder guardarlo).
    """
    # TODO: llama generar_reporte_drift, extrae el resultado de
    # "DatasetDriftMetric" de reporte.as_dict()["metrics"], y arma el
    # diccionario de salida documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def guardar_reporte_html(reporte: Report, ruta_salida: str | Path) -> Path:
    """Guarda el reporte como HTML -- el artefacto que va al runbook de monitoreo."""
    # TODO: crea el directorio padre de ruta_salida si no existe, guarda
    # el reporte con reporte.save_html(...), y devuelve la ruta como Path.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
