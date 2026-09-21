"""Reporte de explicabilidad automático (SHAP) para cumplimiento regulatorio.

Genera un reporte en Markdown con:
1. Los factores globales que más pesan en las decisiones del modelo
   vigente (para un auditor/regulador).
2. Las "tres razones en lenguaje no técnico" por solicitante para un
   puñado de casos de alto riesgo -- el formato que el Acto II y el
   RACI de este caso exigen explícitamente: "un reporte que un
   solicitante pueda entender".

Funciona tanto con el campeón simple (`LogisticRegression`, vía
`shap.LinearExplainer`) como con un challenger de árboles
(`GradientBoostingClassifier`, vía `shap.TreeExplainer`) -- el reporte
no asume qué tipo de modelo está vigente, porque justamente ese es el
punto: el reporte de gobernanza debe poder generarse sin importar qué
estrategia (A, B o C del Acto V) esté en producción hoy.

Se conecta con `monitoring.drift`: ambos módulos son las dos piezas que
`cli.py monitorear-drift` (drift de entrada) y este módulo
(explicabilidad de las decisiones) exigen juntas para el runbook de
gobernanza de Nivel 3 -- uno responde "¿cambiaron los datos?", el otro
"¿por qué decide lo que decide el modelo vigente?".
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import shap
from sklearn.linear_model import LogisticRegression

from banca.data.loader import cargar_creditos_features
from banca.features.build_features import columnas_features, construir_matriz_features

RUTA_REPORTES = Path(__file__).resolve().parent.parent.parent.parent / "reportes"

NOMBRES_LEGIBLES = {
    "edad": "Edad del solicitante",
    "nivel_educativo_cod": "Nivel educativo",
    "tipo_empleo_cod": "Tipo de empleo",
    "antiguedad_laboral_meses": "Antigüedad laboral",
    "ingresos_mensuales": "Ingresos mensuales",
    "gastos_mensuales_estimados": "Gastos mensuales estimados",
    "ratio_deuda_ingreso": "Relación deuda/ingreso",
    "num_creditos_activos": "Número de créditos activos",
    "num_productos_bancarios": "Número de productos bancarios",
    "historial_pagos_atrasados_12m": "Pagos atrasados en los últimos 12 meses",
    "peor_mora_dias": "Peor mora histórica (días)",
    "score_buro_credito": "Score de buró de crédito",
    "monto_solicitado": "Monto solicitado",
    "plazo_meses": "Plazo del crédito (meses)",
    "tasa_interes_anual": "Tasa de interés anual",
}


def _construir_explainer(modelo, X_background: pd.DataFrame):
    """Devuelve el explainer de SHAP adecuado según el tipo de modelo.

    `LogisticRegression` -> `shap.LinearExplainer(modelo, X_background)`.
    Cualquier otro modelo (ej. `GradientBoostingClassifier`) ->
    `shap.TreeExplainer(modelo)`.
    """
    # TODO: implementa el if/else documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def _top_features_individuales(
    shap_row: np.ndarray, features: list[str], n: int = 3
) -> list[tuple[str, float]]:
    """Devuelve las `n` features con mayor |valor SHAP| de una fila, como (nombre, valor).

    Usa `np.argsort(-np.abs(shap_row))[:n]` para el orden.
    """
    # TODO: implementa según lo documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def generar_reporte(
    modelo,
    version_modelo: str,
    config: dict[str, Any],
    periodo_eval: str | None = None,
    n_muestra: int = 200,
    n_casos_individuales: int = 3,
) -> Path:
    """Genera el reporte de explicabilidad en Markdown y lo guarda en `reportes/`.

    Pasos:
    1. Si `periodo_eval` es None, usa `config["periodos"]["eval"]`.
    2. Carga los datos con `cargar_creditos_features(config, periodo=periodo_eval)`
       y construye `X_eval` con `construir_matriz_features` (usa
       `columnas_features(config)` para los nombres de columnas).
    3. Toma una muestra de `X_eval` (`n_muestra`, `random_state=42`),
       construye el explainer con `_construir_explainer` y calcula
       `shap_values` sobre esa muestra.
    4. Si `shap_values.values` tiene 3 dimensiones (muestras, features,
       clases), quédate con la clase positiva (índice 1).
    5. Calcula la importancia global: media de `|valores|` por columna,
       ordenada descendente, top 5.
    6. Calcula `proba_riesgo` con `modelo.predict_proba(muestra)[:, 1]` y
       toma los `n_casos_individuales` con mayor probabilidad.
    7. Arma el Markdown con dos secciones ("Factores globales" y "Casos
       individuales de alto riesgo -- tres razones por solicitud"),
       usando `NOMBRES_LEGIBLES` para los nombres legibles y
       `_top_features_individuales` para el top-3 por caso.
    8. Guarda el archivo en `RUTA_REPORTES / f"reporte_explicabilidad_{fecha}.md"`
       (fecha UTC, formato `%Y-%m-%d`; crea `RUTA_REPORTES` si no existe)
       y devuelve la ruta.

    Returns
    -------
    La ruta (`Path`) del archivo Markdown generado.
    """
    # TODO: implementa los 8 pasos documentados arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
