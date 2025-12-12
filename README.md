# Tarea 4 – ATSP con Gurobi / CPLEX

**Curso de Optimización**

Este repositorio corresponde a la **Tarea 4** del curso de Optimización y aborda el
**Problema del Viajante Asimétrico (ATSP)**.

Se implementó un flujo completo para:

* Generar instancias ATSP
* Resolverlas mediante formulaciones clásicas
* Comparar desempeño entre solvers

Las instancias se resolvieron utilizando dos formulaciones:

* **MTZ (Miller–Tucker–Zemlin)**
* **Gavish & Graves (GG)**

y dos solvers de optimización:

* **Gurobi**
* **CPLEX**

---

##  Estructura del proyecto

```bash
tarea_ATSP/
├── solve_all_final.py              # Script principal de ejecución
├── solve_gg_gurobi.py              # Formulación GG con Gurobi
├── solve_mtz_gurobi.py             # Formulación MTZ con Gurobi
├── solve_gg_cplex.py               # Formulación GG con CPLEX
├── solve_mtz_cplex.py              # Formulación MTZ con CPLEX
│
├── generate_small_instances.py     # Generación instancias pequeñas
├── generate_medium_instances.py    # Generación instancias medianas
├── generate_large_instances.py     # Generación instancias grandes
├── files_to_run.txt                # Lista de instancias a ejecutar
│
├── data/
│   └── scaled/                     # Instancias utilizadas en el experimento
│       ├── inst_small_20_generated.csv
│       ├── inst_small_30_generated.csv
│       ├── inst_small_35_generated.csv
│       ├── inst_small_50_generated.csv
│       ├── inst_medium_60_generated.csv
│       ├── inst_medium_90_generated.csv
│       ├── inst_medium_120_generated.csv
│       ├── inst_large_200_generated.csv
│       ├── inst_large_300_generated.csv
│       └── inst_large_400_generated.csv
│
└── results/
    ├── INFORME_FINAL_FULL.csv      # Archivo principal de resultados finales
    ├── INFORME_PROGRESS.csv
    └── PROGRESS.csv
```

---

##  Generación de instancias

Las instancias ATSP fueron generadas **a partir de un dataset base de instancias ATSP en formato CSV**, el cual fue utilizado como insumo para construir matrices de costos asimétricas.

A partir de este dataset base se generaron instancias escaladas, clasificadas según su tamaño:

* **Small**: 20–50 nodos
* **Medium**: 60–120 nodos
* **Large**: 200–400 nodos

Todas las instancias utilizadas en los experimentos finales se encuentran disponibles en:

```bash
data/scaled/
```

permitiendo la **reproducibilidad completa** de los resultados.

---

## Resultados

Los resultados finales del experimento, incluyendo:

* Solver utilizado (Gurobi / CPLEX)
* Formulación (MTZ / GG)
* Tiempo de cómputo
* GAP de optimalidad
* Estado de terminación

se encuentran consolidados en el archivo:

```bash
results/INFORME_FINAL_FULL.csv
```

Este archivo resume completamente la ejecución sobre el conjunto de instancias evaluadas.

---

## ▶ Ejecución

Para ejecutar todos los experimentos de forma automática:

```bash
python3 solve_all_final.py
```

El script ejecuta secuencialmente todas las instancias definidas en `files_to_run.txt`, aplicando los distintos modelos y solvers configurados.
