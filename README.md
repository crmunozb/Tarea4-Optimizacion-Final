# Tarea 4 – ATSP con Gurobi/CPLEX + Generación y Resolución de Instancias

Este repositorio corresponde a la Tarea 4 del curso de Optimización y aborda el Problema del Viajante Asimétrico (ATSP).  
Se implementó un flujo completo para generar instancias, procesarlas y resolverlas utilizando dos formulaciones clásicas **MTZ** y **Gavish & Graves (GG)** en **Gurobi y CPLEX**.

---

##  Estructura del proyecto

```bash
tarea_ATSP/
├── solve_all_final.py              
├── solve_gg_gurobi.py              
├── solve_mtz_gurobi.py             
├── solve_gg_cplex.py               
├── solve_mtz_cplex.py              
│
├── generate_small_instances.py     
├── generate_medium_instances.py    
├── generate_large_instances.py     
├── convert_to_cost_matrix.py       
├── lista_instancias.py             
├── files_to_run.txt                
│
├── data/
│   ├── tsp_dataset.csv             
│   ├── tsp_instances_dataset.csv   
│   └── scaled/                     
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
└── results/                        # Resultados obtenidos al ejecutar los modelos
    ├── INFORME_FINAL_FULL.csv      #  Archivo principal con resultados finales
    ├── final_full_report.csv
    ├── final_report_results.csv
    ├── INFORME_FINAL_PARCIAL.csv
    ├── INFORME_PROGRESS.csv
    └── PROGRESS.csv
```

---

## Resultados del proyecto

Los resultados finales del experimento, incluyendo tiempos, GAP, solver utilizado y desempeño por instancia, se encuentran consolidados en:

 `results/INFORME_FINAL_FULL.csv` ← **archivo principal de resultados finales**

Este archivo resume completamente la ejecución sobre el set de instancias utilizadas en el proyecto.

---

## ▶ Ejecución

```bash
python3 solve_all_final.py
```

---

## Autores

Universidad de Concepción — 2025
