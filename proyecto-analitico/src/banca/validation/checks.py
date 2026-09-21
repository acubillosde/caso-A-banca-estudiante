"""Chequeos de calidad que un pipeline de CI/CD/CT debe poder correr en segundos.

Cuatro garantías, cada una mapeada a un requisito explícito del "Plan
analítico técnico" de `caso.md`:

1. `calcular_psi` / `verificar_psi` -- diagnóstico de drift de Sprint 1
   ("calcular PSI de cada variable de entrada y fijar, por escrito, qué
   valor de PSI dispara una alerta accionable").
2. `verificar_sin_leakage` -- política anti-leakage explícita de
   Sprint 2 ("ninguna variable posterior a la decisión de crédito puede
   usarse como feature de entrada").
3. `verificar_orden_temporal` -- validación temporal estricta de
   Sprint 2 ("entrenar en 2022-Q4, validar en 2023-Q4 -- nunca mezclar
   periodos al azar").
4. `verificar_brecha_sesgo` -- análisis de sesgo de Sprint 2, Exhibit 2
   (desempeño por `tipo_empleo`, no solo agregado).

Estos chequeos son los que `pipelines/dag_reentrenamiento.py` debe correr
antes de promover un modelo, y los que `tests/test_validation.py`
prueba con datos sintéticos pequeños (sin necesitar la bodega real).

TODO (estudiante): implementa las cinco funciones de abajo. Corre
`pytest tests/test_validation.py -v` para autoevaluar tu implementación
contra estas mismas firmas -- presta especial atención a los casos de
borde que los tests cubren (nulos reales, periodos invertidos).
"""
from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.metrics import recall_score

from banca.features.build_features import COLUMNAS_NO_FEATURE, columnas_features, feature_engineering


def calcular_psi(referencia: pd.Series, actual: pd.Series, bins: int = 10) -> float:
    """Population Stability Index entre dos distribuciones de una misma variable.

    `curated_banca` puede traer nulos reales en algunas variables (ver
    `gobernanza-accesos.md`) -- piensa qué le pasaría a `np.quantile` si
    alguno de los breakpoints terminara siendo NaN, y qué harías para
    evitarlo antes de calcular los percentiles.
    """
    # TODO: calcula los breakpoints de `referencia` con np.quantile
    # (bins+1 puntos entre 0 y 1), fuerza los extremos a -inf/+inf para
    # capturar cualquier valor fuera de rango en `actual`, y compara las
    # proporciones de `referencia` vs. `actual` en cada bin con la
    # fórmula estándar de PSI: sum((actual% - ref%) * ln(actual% / ref%)).
    # Evita dividir por cero o tomar log(0) en bins vacíos.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def calcular_psi_variables(
    df_referencia_procesado: pd.DataFrame, df_actual_procesado: pd.DataFrame, config: dict[str, Any]
) -> pd.Series:
    """PSI de cada variable de entrada del modelo, ordenado de mayor a menor drift.

    Recibe los DataFrames YA pasados por `feature_engineering` (no los
    crudos de `curated_banca`): las variables de entrada del modelo
    incluyen columnas codificadas que no existen antes de esa
    transformación. `verificar_psi` hace esa conversión antes de llamar
    a esta función.
    """
    # TODO: para cada columna de columnas_features(config), calcula
    # calcular_psi(referencia, actual) y devuelve una Series ordenada de
    # mayor a menor PSI.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_psi(
    df_referencia: pd.DataFrame, df_actual: pd.DataFrame, config: dict[str, Any]
) -> dict[str, Any]:
    """Compara el PSI de cada variable contra el umbral de `config["validacion"]`.

    Recibe los DataFrames crudos de `curated_banca.creditos_features`
    (los mismos que devuelve `data.loader`) y debe aplicar
    `feature_engineering` internamente -- así el pipeline no tiene que
    acordarse de codificar antes de llamar a este chequeo.

    Returns
    -------
    Diccionario con, al menos: `psi_por_variable`, `umbral`, `dueno_accion`,
    `variables_en_alerta` y `alerta_disparada` (bool).
    """
    # TODO: aplica feature_engineering a ambos DataFrames, calcula
    # calcular_psi_variables, y compara contra
    # config["validacion"]["psi_umbral_alerta"] para armar el diccionario
    # de salida documentado arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_sin_leakage(columnas_modelo: list[str], config: dict[str, Any]) -> None:
    """Falla si alguna columna prohibida (`COLUMNAS_NO_FEATURE`) se coló en el modelo.

    Ninguna columna de `COLUMNAS_NO_FEATURE` (identificador, periodo,
    target) debe aparecer en `columnas_modelo`.
    """
    # TODO: si la intersección entre COLUMNAS_NO_FEATURE y
    # set(columnas_modelo) no está vacía, levanta AssertionError con un
    # mensaje que identifique qué columnas se colaron.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_orden_temporal(periodo_train: str, periodo_eval: str) -> None:
    """Falla si `periodo_eval` no es estrictamente posterior a `periodo_train`.

    Asume el formato `"YYYY-Q#"` usado en todo el caso. Existe para que
    un error de configuración (invertir train/eval, o evaluarlos sobre
    el mismo periodo) falle de forma ruidosa en vez de producir una
    métrica de validación temporal que en realidad no lo es.
    """
    # TODO: convierte cada periodo "YYYY-Q#" a una clave ordenable
    # (año, trimestre) y levanta AssertionError si periodo_eval no es
    # estrictamente posterior a periodo_train.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def verificar_brecha_sesgo(
    df_eval_con_prediccion: pd.DataFrame,
    columna_target: str,
    columna_prediccion: str,
    config: dict[str, Any],
) -> dict[str, Any]:
    """Compara el recall por segmento (`tipo_empleo`) contra la brecha máxima aceptable.

    Responde exactamente lo que el Exhibit 2 de Sprint 2 pide: ¿el
    modelo evaluado mantiene o reduce la brecha de desempeño entre
    segmentos, no solo el desempeño agregado?

    Returns
    -------
    Diccionario con, al menos: `recall_por_segmento`, `brecha_recall`,
    `brecha_maxima_aceptable` y `brecha_aceptable` (bool).
    """
    # TODO: agrupa df_eval_con_prediccion por
    # config["validacion"]["columna_segmento_sesgo"], calcula el recall de
    # cada grupo (columna_target vs. columna_prediccion), y compara la
    # brecha (max - min) contra config["validacion"]["brecha_recall_maxima_aceptable"].
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
