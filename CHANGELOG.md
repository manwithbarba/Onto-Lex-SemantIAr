# Historial de versiones — Onto-Lex (SemantIAr)

Todas las versiones mantienen separación estricta respecto de particiones reservadas y excluyen fragmentos de historias clínicas de pacientes.

## v1.9 (2026-12-13) — Cierre formal curado sobre SNOMED CT Argentina `20260520`

- **Cero significados automáticos sin revisar:** se integraron de forma exhaustiva y disjunta los `186` significados automáticos del bloque revisado en la Enmienda 02 (`150` conceptos) y los `727` significados del censo completo de los `596` conceptos restantes (`186 + 727 = 913`), reduciendo `automatico_codificado` de `913` a **0**.
- **Totales verificados:** `2.554` entradas léxicas (`2.488` activas, `31` excluidas, `35` retiradas editorialmente), `2.759` significados (`2.680` activos, `1.528` emitibles en las 3 ramas clínicas de SNOMED CT Argentina `20260520`), `1.423` conceptos activos únicos (`1.109` emitibles + `314` documentados fuera de alcance).
- **Resguardo contextual completo:** `753` significados activos con pistas positivas y negativas verificadas en 7 compuertas automáticas (`0` palabras comodín, `0` contradicciones entre pistas).
- **Política estricta uno a uno:** paso uniforme de `AAARV`, `AABRV` y `AAMRV` a expansión canónica sin código activo; separación de `HTE` (contextual) frente a `HTEC` (sin exigencia de contexto); incorporación de nuevos segundos significados (`ICD`, `IVP`) y exclusión operativa de las `35` entradas íntegramente en estado `forma_retirada`.
- **Trazabilidad honesta:** separación explícita entre la validación humana ciega manual de Ronda 1 (`43/43 = 100 %` en la subpoblación de `537/596` conceptos) y las `64` tarjetas focalizadas de Ronda 2 registradas como adjudicación asistida supervisada sin métricas de acuerdo interevaluador ciego.
- **Estándares e interfaz web editorial (actualización 2026-12-14):** portal estático offline (`index.html`, modo claro editorial con tipografía `JetBrains Mono` e identidad visual SemantIAr en 4 vistas —*Buscar*, *Probar siglas*, *En cifras* y *Mapa · Avanzado*—, separación de coincidencias exactas frente a relacionadas, explicación clara del origen sobre `104.249` notas desidentificadas de la HSI, `17` especialidades y áreas con vista previa en línea, y mapa dirigido Onto-Lex con vista global progresiva agrupada en 17 áreas, filtros por comportamiento y categoría, abanico automático y capas opcionales hasta `8.337` elementos y `6.649` relaciones) junto con el paquete completo para GitHub + GitHub Pages (`repertorio-lexico-rioplatense.csv`, W3C OntoLex-Lemon + SKOS-XL + SHACL v1.9 con `0` violaciones, HL7 FHIR R4, candidato RF2 `es-AR`, GraphML/Cytoscape, JSON Schema Draft 2020-12 y `CHECKSUMS.sha256`).

## v1.8.1 (2026-12-11) — Cierre formal previo a la eliminación total de automáticos

- `2.554` entradas, `2.747` significados (`1.567` emitibles en `1.145` conceptos), reconciliación doble ciego `L1–L3` (`115` conceptos automáticos pasaron a revisados), permaneciendo `674` conceptos automáticos no observados.
- Publicación formal en OntoLex-Lemon/SHACL, FHIR R4, RF2 y grafos; la evaluación simétrica detectó bloqueo por retención de entradas retiradas en modo `lexical_only`, corregido de raíz en `v1.9`.

## v1.8 (2026-12-11) — Ampliación léxica con curación clínica experta

- Incorporación de `357` formas breves frecuentes desde minería clínica histórica abierta (`32` excluidas de `389` evaluadas) bajo modalidad de revisor único más adjudicación del autor (`2.554` entradas, `2.747` significados).

## v1.7 (2026-12-10) — Curado posterior al piloto clínico

- Resolución de `78` ítems de adjudicación derivados de `450` tarjetas piloto (`2.197` escrituras, `2.388` significados) y retiro editorial de `25` palabras y frases completas del español propensas a falsos positivos.

## v1.6 (2026-12-09) — Corte documental post-Etapa 1 sobre SNOMED CT Argentina `20260520`

- Migración estructural a **significado (sentido)** como unidad de curación sobre SNOMED CT Argentina `20260520` (`2.196` escrituras, `2.370` significados, `1.402` emitibles, `239` decisiones humanas nominales).

## v1.5.4-depurado (2026-11-26) — Versión previamente desplegada en GitHub Pages

- `2.196` entradas sobre catálogo `20250531` (`1.341` SCTIDs). Posteriormente rechazada en auditoría muestral del `09/12/2026` (`7/59 = 11,86 %` de conceptos con observación), lo que motivó la reestructuración por significado de `v1.6` a `v1.9`.

## v1.0 a v1.5.3-final (2026-11-13 a 2026-11-24)

- Evolución desde entradas léxicas planas (`v1.0`: `1.994` entradas; `v1.1.0`: `1.975` entradas + primer grafo en Zenodo; `v1.3`–`v1.4`: `3.232` entradas con patrones ES2018) hasta el modelo `ontolex:LexicalConcept` (`v1.5.0`–`v1.5.3-final`: `1.973` conceptos activos).
