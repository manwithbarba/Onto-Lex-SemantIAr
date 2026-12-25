# Historial de versiones — Onto-Lex (SemantIAr)

Todas las versiones mantienen separación estricta respecto de particiones reservadas y excluyen fragmentos de historias clínicas de pacientes.

## v2.0.0 (2026-12-24) — Reorganización por significado sobre SNOMED CT® Argentina (`20260520`) y portal GitHub Pages

- **Publicación y trazabilidad:** depósito del aporte propio en Zenodo ([`10.5281/zenodo.25605162`](https://doi.org/10.5281/zenodo.25605162), Concept DOI `10.5281/zenodo.25538828`, licencia `CC BY-NC 4.0`), autoría de los **32 creadores** confirmada el 24 de diciembre de 2026 y portal GitHub Pages actualizado con **SNOMED CT® Edición Argentina (`20260520`)** para docencia e investigación no comercial.
- **Arquitectura por ficha canónica y tres capas:** `2.215` fichas canónicas con identificadores estables (`sct-...` / `olx2-...`), `1.451` conceptos SNOMED CT principales (`1.128` emitibles en 3 ramas + `323` fuera de alcance) + `233` códigos alternativos activos (`1.684` SCTIDs únicos verificados en `20260520`), índice documental de `4.727` claves y `2.569` reglas operativas ordenadas (`1.043` directas, `498` contextuales, `997` solo escritura, `31` excluidas), con `22` reglas nuevas y escalas clínicas `"10/10"`, `"6/10"` y `"4/5"` restauradas.
- **Estándares interoperables actualizados:** OntoLex-Lemon / LIME (informe final del grupo comunitario del W3C, 10/05/2016) en Turtle válido enriquecido (`97.084` tripletas, `pyshacl 0.40.2`, `0` violaciones SHACL); HL7 FHIR R4 (`CodeSystem`, `ValueSet` y `ConceptMap` con `targetVersion` separada, `draft`, `experimental: true`, `caseSensitive: true`, `equivalence: "relatedto"`); reclasificación a `1.016` propuestas preparatorias de sinónimos (`16` existentes ES, `2` solo EN, `998` nuevas; no es importación RF2); y grafos completos (`3.666` nodos, `1.663` aristas, `212` `snomed_is_a`, GraphML completo).
- **Evaluación en desarrollo (`1.544` menciones médicas):** `660` → `664` exactas (`+0,26` pp; IC 95 % `[-0,13; +0,69]`; `p ≈ 0,289`, no se demostró superioridad), `1.050` → `1.052` localizadas, `895` → `904` entre 50 opciones y `200` → `197` error conceptual adjudicado. **`Onto-Lex 1.9` permanece como configuración primaria sellada de la tesis doctoral.**
- **Portal web editorial (`index.html`):** actualización integral a 5 vistas (*Buscar*, *Probar siglas*, *En cifras*, *Novedades 2.0* y *Mapa · Avanzado*) 100 % autocontenido offline con búsqueda por SCTID, jerarquías `snomed_is_a` interactivas y descarga CSV directa.

## v1.9 (2026-12-22 / cierre 2026-12-13) — Configuración primaria sellada (`10.5281/zenodo.25538829`)

- `2.554` entradas léxicas (`2.488` activas, `31` excluidas, `35` retiradas), `2.759` significados (`1.528` emitibles en `1.109` conceptos de las tres ramas de SNOMED CT Argentina `20260520`), `0` significados automáticos sin revisar y `753` significados contextuales activos.
- Publicación inicial en Zenodo (`10.5281/zenodo.25538829`) con los 32 integrantes y portal interactivo v1.9 en GitHub Pages.

## v1.8.1 (2026-12-11) — Cierre formal previo a la eliminación total de automáticos

- `2.554` entradas, `2.747` significados (`1.567` emitibles en `1.145` conceptos), reconciliación doble ciego `L1–L3`.

## v1.8 (2026-12-11) — Ampliación léxica con curación clínica experta

- Incorporación de `357` formas breves frecuentes desde minería clínica histórica abierta (`32` excluidas de `389` evaluadas).

## v1.7 (2026-12-10) — Curado posterior al piloto clínico

- Resolución de `78` ítems de adjudicación derivados de `450` tarjetas piloto (`2.197` escrituras, `2.388` significados) y retiro editorial de `25` palabras completas del español.

## v1.6 (2026-12-09) — Migración por significado sobre SNOMED CT Argentina `20260520`

- Reestructuración por significado como unidad de curación (`2.196` escrituras, `2.370` significados, `1.402` emitibles).

## v1.0 a v1.5.4-depurado (2026-11-13 a 2026-11-26)

- Evolución inicial desde entradas léxicas planas (`v1.0`: `1.994` entradas) hasta el modelo `ontolex:LexicalConcept` (`v1.5.x`), posteriormente reemplazado por la reestructuración por significado de `v1.6`–`v1.9` y por fichas canónicas en `v2.0.0`.
