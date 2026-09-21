"""DAG de Airflow: data -> features -> train -> validate -> registrar en MLflow.

Debe orquestar, tarea por tarea, exactamente lo que un estudiante corre
a mano desde la terminal con `cli.py` (ver ese archivo). Este DAG **no**
debe tener lógica de negocio propia -- cada tarea debe importar y llamar
una función de `cli.py`, la misma que ejecuta el comando de línea de
comandos:

    validar_datos_disponibles --> cli.cargar
    entrenar_challenger        --> cli.entrenar (registrar=False)
    validar_modelo             --> cli.validar
    registrar_si_pasa_validacion --> cli.entrenar (registrar=True), condicionado

Esto es deliberado (ver `README.md`, sección de niveles de madurez):
automatizar en el Nivel 2 significa que Airflow dispara el MISMO código
que ya construiste y probaste a mano en el Nivel 1 -- no una
reimplementación paralela que puede divergir con el tiempo.

TODO (estudiante): completa el cuerpo de cada `@task` (la estructura del
DAG -- tasks, dependencias, decoradores -- ya está armada, no la
cambies). Antes de esto, `src/banca/` debe estar completamente
implementado y sus tests deben pasar.

Cómo ponerlo a correr
----------------------
1. Instala el paquete en modo editable dentro del entorno de Airflow:

       pip install -e /opt/airflow/casos/caso-A-banca/proyecto-analitico

2. Copia (o symlink) este archivo dentro de `infra-curso-mlops/infra/docker/airflow/dags/`:

       ln -s $(pwd)/dag_reentrenamiento.py \
           ../../../infra-curso-mlops/infra/docker/airflow/dags/dag_reentrenamiento_banca.py

3. Levanta el stack (`cd infra-curso-mlops/infra/docker && docker compose up -d`), abre
   http://localhost:8080 y dispara `reentrenamiento_scoring_banca`.
Montaje en el contenedor: el `docker-compose.yml` de `infra-curso-mlops` monta este repositorio en `/opt/airflow/casos/<caso>` (la variante `estudiante`/`solucion` se elige con `CASO_VARIANTE` en su `.env`). Este repo debe estar en la rama `nivel-2-cicd` o posterior.
"""
from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

from airflow.decorators import dag, task

RUTA_PROYECTO_EN_CONTENEDOR = (
    "/opt/airflow/casos/caso-A-banca/proyecto-analitico"
)
if RUTA_PROYECTO_EN_CONTENEDOR not in sys.path:
    sys.path.insert(0, RUTA_PROYECTO_EN_CONTENEDOR)

TRACKING_URI = "http://mlflow:5000"  # servicio `mlflow` del mismo docker-compose
ESTRATEGIA = "b"  # gradient boosting -- ver README.md para por qué es el default


@dag(
    dag_id="reentrenamiento_scoring_banca",
    description=(
        "Nivel 2/3: entrena la Estrategia B sobre curated_banca, corre los cuatro "
        "chequeos de validation.checks, y solo registra el modelo en el MLflow "
        "Model Registry si pasa todos. Cada tarea llama a la misma función que "
        "cli.py expone para uso manual."
    ),
    start_date=datetime(2024, 1, 1),
    schedule=None,  # disparo manual o por sensor de drift -- ver Nivel 3 en el README
    catchup=False,
    tags=["caso-A-banca", "proyecto-analitico"],
)
def reentrenamiento_scoring_banca():

    @task
    def validar_datos_disponibles() -> dict:
        """Reusa `cli.cargar`: si la bodega no tiene datos para el periodo, debe
        fallar aquí en vez de fallar más adelante, a mitad del entrenamiento.

        Returns
        -------
        Un diccionario con `periodo_train` y `periodo_eval` (de `config["periodos"]`),
        para pasar por XCom a las siguientes tareas.
        """
        # TODO: importa cargar_config (banca.config) y cargar (cli), llama
        # cargar(periodo=...) para ambos periodos de config["periodos"], y
        # devuelve el diccionario documentado arriba.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def entrenar_challenger(periodos: dict) -> dict:
        """Reusa `cli.entrenar` sin `--registrar` -- el modelo debe quedar logueado
        en MLflow pero sin reemplazar al campeón hasta pasar `validar_modelo`.
        """
        # TODO: importa entrenar (cli) y llámalo con ESTRATEGIA, los periodos
        # recibidos, TRACKING_URI, y registrar=False.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def validar_modelo(periodos: dict) -> dict:
        """Reusa `cli.validar` -- los cuatro chequeos de `validation.checks`."""
        # TODO: importa validar (cli) y llámalo con los periodos recibidos.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    @task
    def registrar_si_pasa_validacion(resultado_challenger: dict, resultado_validacion: dict, periodos: dict) -> str:
        """Solo si los chequeos de `validar_modelo` pasan, debe volver a entrenar
        (mismo periodo, misma semilla -> mismo modelo) con `--registrar` para
        dejarlo versionado.

        Reentrenar en vez de reusar el run anterior es una simplificación
        deliberada de este lab: mantiene `cli.entrenar` como el único lugar
        que sabe registrar un modelo, en vez de que el DAG manipule el
        Model Registry directamente.

        Returns
        -------
        Un string legible que indique si se promovió el modelo o no, y por qué.
        """
        # TODO: revisa las claves de resultado_validacion que devuelve
        # cli.validar (psi_alerta_disparada, brecha_recall_aceptable) para
        # decidir si promover. Si no pasa, devuelve un mensaje "NO PROMOVIDO"
        # con la razón; si pasa, vuelve a llamar cli.entrenar con
        # registrar=True y devuelve un mensaje "PROMOVIDO" con el run_id.
        raise NotImplementedError("TODO: implementar según las instrucciones del caso")

    periodos = validar_datos_disponibles()
    resultado_challenger = entrenar_challenger(periodos)
    resultado_validacion = validar_modelo(periodos)
    registrar_si_pasa_validacion(resultado_challenger, resultado_validacion, periodos)


reentrenamiento_scoring_banca()
