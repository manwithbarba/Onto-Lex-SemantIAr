# Onto-Lex · Versión 1.9 — Grafo de Conocimiento SNOMED CT Argentina

Este subdirectorio reúne las exportaciones estructuradas del grafo heterogéneo de **Onto-Lex v1.9** (Proyecto SemantIAr) vinculado a **SNOMED CT Edición Argentina (`20260520`)**, sin fragmentos clínicos de pacientes.

## Composición verificada

| Elemento | Conteo |
|---|---:|
| Especialidades clínicas (`specialty`) | **14** |
| Familias sintácticas (`family`) | **6** |
| Entradas léxicas (`lexical_entry`) | **2.554** |
| Conceptos activos SNOMED CT `20260520` (`snomed_concept`) | **1.423** |
| Ancestros puente (`snomed_ancestor`, ≥ 3 hijos) | **94** |
| Aristas jerárquicas `snomed_is_a` | **594** (205 directas + 389 hacia ancestros) |
| Total nodos / aristas | **4.091 / 7.590** |

## Archivos

- `semantiar_grafo_conocimiento.json`: formato nativo JSON con nodos, aristas y layout orbital determinista (`seed=42`).
- `semantiar_ontolex_grafo.graphml`: XML GraphML compatible con Gephi, yEd y NetworkX.
- `semantiar_ontolex_cytoscape.json`: formato estándar `elements.nodes` / `elements.edges` para Cytoscape.
