"""Entrenamiento de las tres estrategias del Sprint 2 (`caso.md`, Plan analítico técnico).

- **Estrategia A:** regresión logística -- baseline explicable (Sprint 1).
- **Estrategia B:** gradient boosting con validación temporal estricta
  (entrenar en `periodo_train`, evaluar en `periodo_eval` -- nunca mezclar
  periodos al azar).
- **Estrategia C:** gradient boosting segmentado por `tipo_empleo`, para
  comparar contra el modelo único (Sprint 2, Exhibit 2: ¿reduce o
  mantiene la brecha de desempeño entre segmentos?).

Cada llamada a `entrenar()` debe entrenar UNA estrategia, registrarla en
MLflow con sus métricas de holdout y de `periodo_eval`, y opcionalmente
dejarla versionada en el Model Registry -- el mismo patrón de
`04-stack-tecnico/lab-nivel1-semiautomatizado/src/train.py`, pero
apuntando a la bodega real en vez de al CSV, y reutilizando
`features.build_features` en vez de tener su propia copia.

Esto es lo que invoca `cli.py train` y, con el mismo código, lo que
debe orquestar `pipelines/dag_reentrenamiento.py` -- el DAG no debe
reentrenar con lógica propia, debe llamar a esta función.

TODO (estudiante): implementa `ModeloSegmentado`, `evaluar` y `entrenar`
siguiendo el Sprint 2 de `caso.md`. Corre `pytest tests/test_models.py -v`
para autoevaluar tu implementación contra estas mismas firmas.
"""
from __future__ import annotations

from typing import Any

import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

from banca.data.loader import cargar_creditos_features
from banca.features.build_features import construir_matriz_features

ESTRATEGIAS_VALIDAS = ("a", "b", "c")


class ModeloSegmentado:
    """Un modelo sklearn-compatible por valor de `columna_segmento` (Estrategia C).

    Debe exponer `predict`/`predict_proba` como cualquier estimador de
    scikit-learn, enrutando cada fila de `X` al sub-modelo de su
    segmento -- así `models.predict` y `validation.checks` no necesitan
    saber si están hablando con un modelo único o segmentado.
    """

    def __init__(self, modelos_por_segmento: dict[Any, GradientBoostingClassifier], columna_segmento: str):
        self.modelos_por_segmento = modelos_por_segmento
        self.columna_segmento = columna_segmento

    def _predecir_por_segmento(self, X: pd.DataFrame, metodo: str):
        """Enruta cada fila de `X` al sub-modelo de su propio segmento y llama
        `metodo` (`"predict"` o `"predict_proba"`) sobre él.

        Debe lanzar `ValueError` si `X` trae un valor de `columna_segmento`
        para el que no hay sub-modelo entrenado -- la Estrategia C no
        puede puntuar un segmento que no vio en entrenamiento. El
        resultado debe devolverse en el mismo orden que las filas de `X`
        (usa el índice de `X` para reordenar al final).
        """
        # TODO:
        # 1. Verifica que todos los valores de X[self.columna_segmento]
        #    tengan un sub-modelo en self.modelos_por_segmento; si no,
        #    levanta ValueError.
        # 2. Agrupa X por columna_segmento, llama getattr(sub_modelo, metodo)
        #    sobre cada grupo, y combina los resultados reindexando por
        #    X.index para preservar el orden original de las filas.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    def predict(self, X: pd.DataFrame):
        return self._predecir_por_segmento(X, "predict")

    def predict_proba(self, X: pd.DataFrame):
        return self._predecir_por_segmento(X, "predict_proba")


def entrenar_modelo_base(estrategia: str, X_train: pd.DataFrame, y_train: pd.Series, config: dict[str, Any]):
    """Instancia y ajusta el modelo de una estrategia sobre (X_train, y_train).

    - "a": LogisticRegression con los parámetros de `config["modelos"]["estrategia_a"]`.
    - "b": GradientBoostingClassifier con los parámetros de `config["modelos"]["estrategia_b"]`.
    - "c": un `GradientBoostingClassifier` POR VALOR de la columna de
      segmento (`config["modelos"]["estrategia_c_segmentada"]`), envueltos
      en un `ModeloSegmentado`.

    Debe levantar `ValueError` para cualquier otra estrategia.

    Función pública (no solo un detalle interno de `entrenar`): `cli.py
    validar` también la usa para ajustar un modelo de referencia con el
    que auditar sesgo, sin duplicar esta lógica.
    """
    # TODO: usar config["modelos"] para instanciar y entrenar el modelo
    # correspondiente a `estrategia` (ver los tres casos en el docstring).
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def evaluar(modelo, X: pd.DataFrame, y: pd.Series) -> dict[str, float]:
    """Evalúa cualquier modelo (único o `ModeloSegmentado`) con la misma vara.

    Debe devolver un diccionario con exactamente las claves `accuracy`,
    `precision`, `recall` y `roc_auc`.
    """
    # TODO: usar modelo.predict(X) y modelo.predict_proba(X) junto con
    # las funciones de sklearn.metrics ya importadas arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")


def entrenar(
    config: dict[str, Any],
    estrategia: str = "b",
    tracking_uri: str | None = None,
    periodo_train: str | None = None,
    periodo_eval: str | None = None,
    registrar: bool = False,
    engine=None,
) -> dict[str, Any]:
    """Entrena una estrategia, la loguea en MLflow y opcionalmente la registra.

    Parameters
    ----------
    estrategia: "a" (logística), "b" (gradient boosting) o "c" (segmentada).
    tracking_uri, periodo_train, periodo_eval: si no se dan, se toman de `config`.
    registrar: si True, deja el modelo versionado en el Model Registry de
        MLflow bajo `config["modelos"]["nombre_registro_mlflow"]`.
    engine: engine de SQLAlchemy ya construido (para tests); si no se da,
        `cargar_creditos_features` construye uno nuevo.

    Returns
    -------
    Un diccionario con, al menos, `run_id`, `estrategia`, `metricas_holdout`
    y `metricas_produccion`.
    """
    if estrategia not in ESTRATEGIAS_VALIDAS:
        raise ValueError(f"Estrategia desconocida: {estrategia!r}. Usa una de {ESTRATEGIAS_VALIDAS}.")

    # TODO, en orden:
    # 1. Resuelve periodo_train/periodo_eval/tracking_uri desde config si
    #    no se dieron como argumento; configura mlflow (set_tracking_uri,
    #    set_experiment) usando config["modelos"]["experimento_mlflow"].
    # 2. Carga df_train_completo y df_eval con data.loader.cargar_creditos_features
    #    (periodo_train y periodo_eval respectivamente), y construye las
    #    matrices de features con construir_matriz_features.
    # 3. Divide (X_completo, y_completo) en train/holdout con train_test_split
    #    (25% holdout, estratificado, random_state=42) -- NUNCA entrenar
    #    con periodo_eval, esa es la validación temporal estricta del caso.
    # 4. Dentro de un mlflow.start_run(): loguea los parámetros relevantes,
    #    entrena con entrenar_modelo_base, evalúa con evaluar() tanto en
    #    holdout como en periodo_eval, loguea las métricas (incluida la
    #    degradación holdout->producción), y loguea el modelo con
    #    mlflow.sklearn.log_model (registered_model_name solo si `registrar`).
    # 5. Devuelve el resumen con la forma documentada arriba.
    raise NotImplementedError("TODO: implementar según las instrucciones del caso")
