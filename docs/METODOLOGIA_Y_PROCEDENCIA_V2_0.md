# Metodología, procedencia y alcance — Onto-Lex 2.0.0

## 1. Arquitectura organizada por ficha canónica

`Onto-Lex 2.0.0` organiza el aporte léxico rioplatense en **2.215 fichas canónicas** (`363` registran más de una forma original en `formas_originales_agrupadas`, de las cuales `361` agrupan más de una fila de origen en `n_filas_origen_agrupadas`; la diferencia corresponde a `BCRD` y `Fosf`, por lo que no todas equivalen a significados médicos distintos): `1.128` vinculadas al alcance de tres ramas clínicas (hallazgos, procedimientos y fármacos), `323` fuera de ese alcance y `764` de solo escritura.

El recurso separa tres capas:
1. **Fichas canónicas propias** (`semantiar_ontolex_v2_0_publico_fichas.json` y `.csv`): claves opacas estables (`public_stable_id`), variantes, pistas contextuales, banderas de exclusión terminológica y resumen de validación.
2. **Índice de consulta documental** (`semantiar_ontolex_v2_0_publico_indice_consulta.json`): `4170` claves normalizadas.
3. **Reglas operativas** (`semantiar_ontolex_v2_0_publico_reglas.json`): `2.569` reglas en el mismo orden (`1.043` directas, `498` contextuales, `997` de solo escritura y `31` excluidas). Preserva los grupos de `pistas_por_sentido` en `511` reglas bajo claves opacas (`sentido_01`, `sentido_02`, ...) y las escalas clínicas (`10/10`, `6/10` y `4/5`).

## 2. Evaluación comparativa en desarrollo frente a Onto-Lex 1.9

Sobre `1.544` menciones médicas de desarrollo (`144` evoluciones; sin abrir ninguna reserva ciega confirmatoria), manteniendo fijos detectores, exclusiones, selectores y modelos de riesgo congelados:

- **Localización (superposición ≥ 50 %):** `1.050` → **`1.052`**.
- **Código correcto entre 50 opciones:** `895` → **`904`** (`895` → `902` en las `1.050` comunes).
- **Código exacto en primer lugar:** `660` → **`664`** (`+6` ganadas, `-2` perdidas; `+0,26` pp; IC 95 % `[-0,13; +0,69]` pp; prueba exacta bilateral `p ≈ 0,289`). No se demostró superioridad.
- **Error conceptual adjudicado (categoría 5 de seis categorías del 10 de diciembre de 2026: 1 código exacto, 2 menor detalle válido —padre, hijo o hermano directo—, 3 pariente vertical lejano, 4 equivalencia formal entre ramas distintas, 5 error conceptual adjudicado y 6 omisión de detección):** `200` → **`197`**.
- **Riesgo de código en `1.050` menciones comunes (sin errores de contexto):** ordenamiento `0,8243` → `0,8225`; sensibilidad en el `30 %` de mayor riesgo `71,50 %` → `71,57 %`; diferencia media en 10 grupos `4,71` → `4,01` pp.
- **Tres zonas operativas al umbral del `20 %` (solo error de código):**
  - *Menciones localizadas propias* (`1.050` en `Onto-Lex 1.9` frente a `1.052` en `Onto-Lex 2.0.0`): **Segura** `461` vs `459`; **Gris** `455` vs `457`; **Alerta** `134` vs `136`.
  - *Menciones localizadas comunes* (`1.050` en ambas configuraciones, recalculadas sobre `registro_por_mencion_sin_texto.csv`): **Segura** `461` vs `459`; **Gris** `455` vs `455`; **Alerta** `134` vs `136`.
- **Contexto clínico evaluado por separado:** `55` menciones con error de contexto (`35` de negación o sospecha); la señal específica de contexto detectó `32/35` en el cupo del `30 %`.

La comparación evalúa conjuntamente la reorganización por ficha y `22` reglas nuevas (más una lista de variantes modificada en modo solo escritura); no aísla causalmente el efecto de la arquitectura. **Onto-Lex 1.9 permanece como configuración primaria sellada de la tesis.** Este recurso no agota el léxico clínico rioplatense.

## 3. Reproducibilidad de corridas nuevas vs. paridad histórica

La repetición idéntica bit a bit corresponde únicamente a las corridas nuevas. En el contraste histórico contra la ejecución sellada de diciembre (`all_scientific_parity_passed = false`, `all_byte_identical = false`) se observaron diferencias en:
- **Orden de listas de 50 opciones (`pool50_order_diffs`):** Cuarta `26`, Quinta `30`.
- **Orden entre los cinco primeros puestos (`top5_order_diffs`):** Cuarta `6`, Quinta `8`.
- **Probabilidades con desvío mayor a `0,0001` (`prob_diffs_gt_1e4`):** Cuarta `222`, Quinta `262`.
- **Desvío máximo solo en probabilidades (`max_prob_diff`):** Cuarta `0.00328629`, Quinta `0.00443165`.
- **Desvío máximo en cualquier variable numérica (`max_float_diff`):** Cuarta `0.02933264` (`u_perdida_precision`), Quinta `0.01481722` (`ce_group_top1_margin`).

Los bordes, primeros códigos y señales de contexto coincidieron en las `1.558` marcas emitidas.

## 4. Límites de los controles estructurales

El grafo RDF sigue el modelo **OntoLex-Lemon / LIME**, publicado como **informe final del grupo comunitario Ontology-Lexica del W3C (10 de mayo de 2016)** (no es una Recomendación formal del W3C). Cumplir el perfil SHACL local con `pyshacl 0.40.2` verifica restricciones estructurales del grafo; no certifica cada distinción lingüística ni la exactitud médica individual.
