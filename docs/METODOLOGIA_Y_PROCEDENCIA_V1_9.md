# Metodología, estructura por significado y procedencia — Onto-Lex v1.9

## 1. Unidad de representación: el significado (sentido)

Desde la versión `1.6` y de forma consolidada en **Onto-Lex v1.9**, la unidad de análisis y curación es el **significado (sentido)** de cada forma escrita (`ontolex:LexicalEntry -> ontolex:LexicalSense -> skos:Concept / SNOMED CT`), y no el par aislado sigla–código. Este diseño permite:

- Registrar múltiples significados para una misma escritura abreviada (polisemia clínica, p. ej. `FA` como *fibrilación auricular* o *medición de fosfatasa alcalina*) con pistas positivas y negativas cruzadas.
- Reunir múltiples escrituras y variantes ortográficas que evocan un mismo concepto clínico (`ontolex:LexicalConcept`).
- Documentar explícitamente significados sin código autónomo dentro de las tres ramas clínicas evaluables (`Hallazgo clínico`, `Procedimiento` y `Fármaco`), diferenciando expansiones léxicas limpias (`expansion_canonica_sin_codigo`), conceptos activos de otras ramas de SNOMED CT (`fuera_de_alcance`), exclusiones expresas (`excluido_no_marcar`) y escrituras retiradas (`forma_retirada`).

## 2. Distribución verificada por estado (`2.759` significados)

| Estado (`estado`) | Significados | ¿Emite código en 3 ramas? |
|---|---:|---|
| `revisado_correcto` | 1.195 | Sí |
| `revisado_corregido` | 285 | Sí |
| `depende_del_contexto` | 44 | Sí (condicionado a pistas) |
| `automatico_reemplazo_snomed` | 4 | Sí (reemplazo oficial 20260520) |
| `expansion_canonica_sin_codigo` | 784 | No (solo expansión léxica) |
| `fuera_de_alcance` | 360 | No (documentado en otra rama SNOMED CT) |
| `forma_retirada` | 48 | No (retirada editorialmente; 35 entradas omitidas del paquete operativo) |
| `excluido_no_marcar` | 31 | No (exclusión expresa) |
| `revisado_no_codificable` | 8 | No (revisado sin código asignable) |
| `automatico_codificado` | **0** | Prohibido por esquema SHACL v1.9 |
| **Total** | **2.759** | **1.528 emitibles** |

## 3. Distribución transparente por modalidad de validación

| Modalidad (`modalidad_validacion`) | Significados | Descripción honesta del procedimiento |
|---|---:|---|
| `doble_revisor_independiente_L1_L3` | 247 | Confirmación concordante de dos revisores clínicos independientes |
| `validacion_humana_ciega_muestral_ronda1` | 60 | Validación humana ciega manual del investigador principal en Ronda 1 (`43/43 = 100 %` en subpoblación `537/596`) |
| `curacion_computacional_doble_evaluador_adjudicada_respaldada_muestreo_ciego_ronda1` | 594 | Censo computacional doble adjudicado y auditado por el muestreo ciego manual de Ronda 1 |
| `revisor_unico_mas_autor` | 593 | Revisión clínica simple con adjudicación del autor (sin métricas de acuerdo entre revisores) |
| `anotador_unico_mas_investigador_principal_asistido` | 197 | Consolidación de validación asistida (Enmienda 02, sin acuerdo interevaluador independiente) |
| `adjudicacion_asistida_con_agente_externo_supervisada_por_investigador` | 76 | Remediación focalizada de Ronda 2 (64 tarjetas, Enmienda 03), supervisada por el investigador sin cálculo de acuerdo ciego |
| `reemplazo_snomed_oficial` | 4 | Sustitución determinista por tabla oficial de reemplazos SNOMED CT Argentina `20260520` |
| `regla_automatica_sin_revision` | 927 | Sentidos no emitibles (`expansion_canonica_sin_codigo` y `fuera_de_alcance`) clasificados por regla estructural |
| `exclusion_editorial` | 61 | Retiros editoriales y exclusiones explícitas (`forma_retirada` / `excluido_no_marcar`) |

## 4. Compuertas de calidad verificadas en v1.9

1. **Integridad terminológica SNOMED CT `20260520`:** 100 % de los `1.528` sentidos emitibles apuntan a conceptos activos en las 3 ramas clínicas (`1.109` conceptos únicos); 100 % de los códigos totales (`1.423` conceptos) están activos en la edición `20260520`.
2. **Compuertas contextuales (`G1–G7`):** los `753` sentidos activos que requieren contexto poseen al menos 5 pistas positivas verificadas, exclusión cruzada en formas multisentido (`156` formas polisémicas activas), `0` palabras comodín de lista negra y `0` contradicciones entre pistas positivas y negativas.
3. **Derivación estricta de categoría por forma:** la categoría de cada entrada (`Hallazgo clínico`, `Procedimiento`, `Fármaco`, `Multijerarquía`, `Sin categoría`, `No marcar`) se deriva de sus sentidos activos y nunca por asignación arbitraria.
4. **Conformidad estructural y reproducibilidad:** validación W3C SHACL (`pyshacl 0.40.2`, `0` violaciones sobre `141.414` tripletas), validación JSON Schema Draft 2020-12 y generación determinista idéntica bit a bit (`seed = 42`).

## 5. Límites metodológicos declarados

- Los tramos asistidos (Enmienda 02 y las 64 tarjetas focalizadas de Ronda 2) no permiten calcular índices de concordancia interobservador humana ciega (`kappa` o `AC1`).
- Un resultado `PASS` en compuertas estructurales (SHACL, JSON Schema, SHA-256) garantiza consistencia formal y ausencia de fugas, pero no sustituye la evaluación empírica en corpus clínicos independientes.
- Las `35` entradas íntegramente en estado `forma_retirada` se conservan documentadas en los archivos maestros para trazabilidad histórica entre versiones, pero quedan omitidas de la ejecución automática para no generar bloqueos sobre el catálogo oficial.
