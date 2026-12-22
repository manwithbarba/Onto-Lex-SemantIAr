# Onto-Lex · Versión 1.9

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25538829.svg)](https://doi.org/10.5281/zenodo.25538829)

**Recurso léxico clínico del español rioplatense (Proyecto SemantIAr — Universidad Nacional de La Plata)** vinculado a **SNOMED CT® Edición Argentina (`20260520`)**, publicado en estándares abiertos e interoperables bajo licencia **CC BY 4.0** para investigación y docencia.

- **Depósito en Zenodo (v1.9):** [https://doi.org/10.5281/zenodo.25538829](https://doi.org/10.5281/zenodo.25538829) ([registro](https://zenodo.org/records/25538829))
- **DOI de todas las versiones (concepto):** [https://doi.org/10.5281/zenodo.25538828](https://doi.org/10.5281/zenodo.25538828)
- **Portal interactivo (GitHub Pages):** [https://manwithbarba.github.io/Onto-Lex-SemantIAr/](https://manwithbarba.github.io/Onto-Lex-SemantIAr/)
- **Descarga directa CSV (formato portal):** [`repertorio-lexico-rioplatense.csv`](https://manwithbarba.github.io/Onto-Lex-SemantIAr/repertorio-lexico-rioplatense.csv)
- **Diccionario completo por significado:** [`semantiar_ontolex_v1_9_diccionario.csv`](semantiar_ontolex_v1_9_diccionario.csv) · [`semantiar_ontolex_v1_9_diccionario.json`](semantiar_ontolex_v1_9_diccionario.json)
- **Repositorio fuente:** [https://github.com/manwithbarba/Onto-Lex-SemantIAr](https://github.com/manwithbarba/Onto-Lex-SemantIAr)

---

## 1. Resumen cuantitativo verificado (`v1.9` · 2026-12-13)

| Dimensión | Conteo verificado | Alcance y aclaración |
|---|---:|---|
| Fuente empírica de minería léxica | **104.249 notas** | Notas clínicas desidentificadas de la Historia de Salud Integrada (HSI, Prov. de Buenos Aires; consultas ambulatorias e internación), evaluadas por el investigador y anotadores clínicos (**0 textos clínicos en este repositorio**) |
| Entradas léxicas (`ontolex:LexicalEntry`) | **2.554** | 2.488 activas + 31 excluidas (`excluido_no_marcar`) + 35 retiradas editorialmente (`forma_retirada`) |
| Formas escritas (`ontolex:Form`) | **6.145** | Formas canónicas + variantes ortográficas registradas |
| Significados / sentidos (`ontolex:LexicalSense`) | **2.759** | 2.680 activos; **1.528 emitibles** en 3 ramas clínicas; **0 en estado automático sin revisión** |
| Conceptos SNOMED CT Argentina `20260520` | **1.423** | **1.109 emitibles** en 3 ramas clínicas (`Hallazgo clínico`, `Procedimiento`, `Fármaco`) + **314 documentados fuera de alcance** |
| Significados contextuales activos | **753** | 100 % verificados en compuertas contextuales (mínimo 5 pistas positivas; exclusión cruzada en 156 formas activas con dos o más significados) |
| Grafo RDF OntoLex-Lemon + SKOS-XL + SHACL | **141.414 tripletas** | Validado con `pyshacl 0.40.2` (`conforms = True`, **0 violaciones**) |
| HL7 FHIR R4 (`CodeSystem` / `ConceptMap`) | **2.554** conceptos | **1.528** destinos emitibles (3 ramas) + **360** fuera de alcance |
| Candidato SNOMED CT RF2 Language Refset `es-AR` | **1.039** filas | Solo formas breves unívocas emitibles con respaldo trazable |
| Grafo de conocimiento completo (`graph/`) | **4.091 / 7.590** | Nodos / aristas (incluye 594 enlaces `snomed_is_a` sobre `20260520`) |
| Mapa dirigido Onto-Lex en portal (`index.html`) | **8.337 / 6.649** | Elementos / relaciones dirigidas en **17 especialidades y áreas** (sobre base embebida de 3.747 / 4.570; vista global progresiva agrupada en 17 áreas y 6.823 elementos sin capas accesorias) |

---

## 2. Qué cambia en Onto-Lex v1.9

Respecto de la publicación web anterior en este repositorio (`v1.5.4-depurado`, `26/11/2026`, posteriormente rechazada en la auditoría muestral del `09/12/2026`), **Onto-Lex v1.9** introduce cinco mejoras estructurales y editoriales verificadas:

1. **Unidad por significado (sentido):** cada forma escrita se descompone en sus significados individuales (`entrada -> sentido -> concepto SNOMED CT`), incluyendo sentidos sin código autónomo y sentidos fuera de las 3 ramas clínicas.
2. **Eliminación total de entradas automáticas sin revisar (`0` restantes):** los `913` significados automáticos heredados de `v1.8.1` (`746` conceptos) fueron revisados y adjudicados de forma exhaustiva (`150` conceptos en la Enmienda 02 + `596` conceptos en el censo integral de la Enmienda 03), dejando **0 significados en estado `automatico_codificado`**.
3. **Actualización al catálogo oficial SNOMED CT Argentina `20260520`:** 100 % de los códigos emitibles (`1.528` sentidos en `1.109` conceptos únicos) y 100 % de los códigos documentados fuera de alcance (`314` conceptos) se encuentran verificados como activos en la edición `20260520`.
4. **Resguardo contextual completo y depuración de retiradas:** `753` significados activos cuentan con pistas positivas y negativas verificadas (`0` palabras comodín, `0` contradicciones entre pistas) y las `35` entradas íntegramente retiradas (`forma_retirada`, incluidas palabras completas del español general retiradas en `v1.7`) quedan documentadas como inactivas y omitidas del paquete operativo (`2547` fichas operativas).
5. **Portal interactivo claro y vista global Onto-Lex progresiva (`index.html`, actualización `2026-12-14`):**
   - **Lenguaje clínico accesible y búsqueda separada:** cuatro secciones (*Buscar*, *Probar siglas*, *En cifras* y *Mapa · Avanzado*) con separación explícita entre coincidencias exactas/variantes y resultados relacionados, explicaciones llanas sobre contexto y jerarquías de **SNOMED CT®**, y declaración transparente del origen sobre **104.249 notas clínicas desidentificadas de la HSI**.
   - **Reorganización en 17 especialidades y áreas:** separación del antiguo grupo general en *Clínica médica* (`445`), *Uso transversal y redacción clínica* (`338`), *Laboratorio* (`144`) y *Diagnóstico por imágenes* (`38`), con vista previa de ejemplos en línea en *En cifras* sin cambiar de pestaña.
   - **Mapa dirigido Onto-Lex sin saturación visual:** el esquema por abreviatura y la **Vista global Onto-Lex** comparten la misma cadena dirigida (`abreviatura → otras escrituras / significados → pistas de contexto → concepto SNOMED CT → concepto más general`) y tripletas formales. Para reducir la carga cognitiva, la vista global inicia agrupada en **17 tarjetas de área**, suma filtros combinables por comportamiento (`166` abreviaturas con 2 o más significados, `561` dependientes del contexto) y categoría clínica, despliega en **abanico abierto** cualquier área o subconjunto de hasta `180` abreviaturas, y apaga por defecto en el lienzo las capas accesorias de *otras escrituras* (`761`) y *pistas de contexto* (`753`) sin omitirlas nunca del panel lateral (con opción de desplegar los `8.337` elementos y `6.649` relaciones dirigidas completos).

Ver el historial completo desde `v1.0` hasta `v1.9` en [`CHANGELOG.md`](CHANGELOG.md).

---

## 3. Declaración obligatoria de procedencia y límites metodológicos

- **Trazabilidad honesta por modalidad de revisión:** en **Onto-Lex v1.9** se distinguen explícitamente las modalidades aplicadas en cada sentido (`modalidad_validacion`), sin presentar tramos asistidos como doble lectura humana independiente:
  - **Validación humana ciega muestral (Ronda 1):** `60` sentidos (`43/43 = 100 %` de validez conceptual en la muestra ciega sobre la subpoblación de `537/596` conceptos del censo).
  - **Curación computacional doble adjudicada respaldada por muestreo ciego (Ronda 1):** `594` sentidos.
  - **Doble revisor independiente (`L1–L3`):** `247` sentidos confirmados.
  - **Revisor único más autor / anotador único asistido:** `593` + `197` sentidos.
  - **Adjudicación asistida con agente externo supervisada por el investigador (Ronda 2, Enmienda 03):** `76` sentidos (`64` tarjetas focalizadas), **sin cálculo de índices de acuerdo interobservador humano ciego** (`kappa`/`AC1`).
  - **Regla determinista de alcance o sin código (`expansion_canonica_sin_codigo` / `fuera_de_alcance`), exclusiones editoriales y reemplazos oficiales SNOMED CT:** `927` + `61` + `4` sentidos.
- **Límite de alcance:** el léxico refleja abreviaturas y formas breves del español clínico rioplatense curadas en el marco del proyecto doctoral SemantIAr; no reemplaza un catálogo nosológico exhaustivo ni un vademécum completo.
- **Privacidad y seguridad verificadas:** este paquete contiene **0 fragmentos de historias clínicas reales**, **0 datos identificables de pacientes o profesionales** y **0 claves, contraseñas o credenciales**. Ver [`docs/POLITICA_PRIVACIDAD_Y_SEGURIDAD.md`](docs/POLITICA_PRIVACIDAD_Y_SEGURIDAD.md).

---

## 4. Estructura completa del repositorio

| Ruta | Descripción |
|---|---|
| `index.html` | Portal web editorial autocontenido offline de **Onto-Lex · Versión 1.9** (4 vistas: *Buscar*, *Probar siglas*, *En cifras* y *Mapa · Avanzado*; modo claro por defecto, búsqueda exacta separada de relacionados, 17 especialidades y áreas con vista previa en línea, y mapa dirigido Onto-Lex con vista global progresiva agrupada, filtros clínicos/contextuales, capas opcionales y descarga CSV/PNG/JSON) |
| `repertorio-lexico-rioplatense.csv` | Tabla plana UTF-8 compatible con el portal (`2.554` entradas léxicas) |
| `semantiar_ontolex_v1_9_diccionario.csv` | Diccionario completo por significado (`2.759` filas, 27 columnas) |
| `semantiar_ontolex_v1_9_diccionario.json` | Diccionario estructurado validado con JSON Schema Draft 2020-12 |
| `ontolex/semantiar_ontolex_ar_v1_9.ttl` | Grafo RDF W3C OntoLex-Lemon + SKOS-XL + `skos:broader` |
| `ontolex/shapes_v1_9.shacl.ttl` | Restricciones estructurales SHACL v1.9 (prohíbe sentidos `automatico_codificado`) |
| `ontolex/shacl_validation_report.json` | Reporte oficial de conformidad `pyshacl` (`conforms = true`, `0` violaciones) |
| `fhir/fhir_codesystem_semantiar_ar.json` | Recurso HL7 FHIR R4 `CodeSystem` (`2.554` conceptos) |
| `fhir/fhir_conceptmap_snomed_ar.json` | Recurso HL7 FHIR R4 `ConceptMap` (`1.528` emitibles + `360` fuera de alcance) |
| `rf2/rf2_candidate_language_refset_ar.tsv` | Candidato SNOMED CT RF2 Language Refset `es-AR` (`1.039` filas unívocas) |
| `graph/` | Exportaciones de grafo (`JSON`, `GraphML`, `Cytoscape`) y `graph/README.md` |
| `schemas/semantiar_ontolex_v1_9.schema.json` | JSON Schema Draft 2020-12 |
| `docs/` | Documentación metodológica, guía de interoperabilidad y política de privacidad/seguridad |
| `CHANGELOG.md`, `datapackage.json`, `version_manifest.json`, `CITATION.cff`, `.zenodo.json`, `CHECKSUMS.sha256`, `LICENSE` | Trazabilidad FAIR, citación, verificación SHA-256 y licencia |

---

## 5. Uso sin conexión y verificación de integridad

- **Consulta offline:** descargue `index.html` y ábralo directamente en cualquier navegador moderno (no requiere servidor ni conexión a internet).
- **Verificación de integridad SHA-256 (PowerShell / Linux / macOS):**
  ```bash
  sha256sum -c CHECKSUMS.sha256
  ```
- **Guía programática (Python, SPARQL, FHIR, RF2, GraphML):** consulte [`docs/GUIA_INTEROPERABILIDAD_ESTANDARES.md`](docs/GUIA_INTEROPERABILIDAD_ESTANDARES.md).

---

## 6. Citación y licencia

- **Licencia dual:** los criterios editoriales, expansiones léxicas rioplatenses, pistas contextuales, esquemas OntoLex-Lemon/SHACL/FHIR/RF2, grafos, documentación y portal web se distribuyen bajo **CC BY 4.0** ([`LICENSE`](LICENSE)). **SNOMED®** y **SNOMED CT®** son marcas registradas de SNOMED International; los identificadores SCTID referenciados corresponden a SNOMED CT® Edición Argentina (`20260520`) con fines de investigación y docencia.
- **Cómo citar:** Sánchez Viamonte, J., López Osornio, A., et al. (2026). *Onto-Lex · Versión 1.9 — Léxico Clínico Rioplatense (SemantIAr / SNOMED CT AR 20260520)* [Dataset]. Zenodo. [https://doi.org/10.5281/zenodo.25538829](https://doi.org/10.5281/zenodo.25538829) (DOI de todas las versiones: [10.5281/zenodo.25538828](https://doi.org/10.5281/zenodo.25538828)). El listado completo de los 32 integrantes del proyecto SemantIAr consta en [`CITATION.cff`](CITATION.cff), [`.zenodo.json`](.zenodo.json) y el registro de Zenodo. El archivo ZIP depositado en Zenodo corresponde exactamente al estado del repositorio previo a la incorporación de este DOI (`1d40e7f`).
