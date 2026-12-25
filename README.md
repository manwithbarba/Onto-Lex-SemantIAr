# Onto-Lex · Versión 2.0.0

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25605162.svg)](https://doi.org/10.5281/zenodo.25605162)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC_BY--NC_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)

**Léxico clínico rioplatense organizado por significado y vinculado con SNOMED CT® Edición Argentina (`20260520`) — Proyecto SemantIAr (Universidad Nacional de La Plata).** Recurso con fines estrictamente **docentes y de investigación científica no comercial**.

- **Portal interactivo (GitHub Pages):** [https://manwithbarba.github.io/Onto-Lex-SemantIAr/](https://manwithbarba.github.io/Onto-Lex-SemantIAr/)
- **Depósito oficial en Zenodo (v2.0.0, aporte propio CC BY-NC 4.0):** [https://doi.org/10.5281/zenodo.25605162](https://doi.org/10.5281/zenodo.25605162) ([registro](https://zenodo.org/records/25605162))
- **DOI de todas las versiones (concepto):** [https://doi.org/10.5281/zenodo.25538828](https://doi.org/10.5281/zenodo.25538828)
- **Versión primaria sellada de la tesis doctoral (`v1.9`):** [https://doi.org/10.5281/zenodo.25538829](https://doi.org/10.5281/zenodo.25538829)
- **Descarga directa CSV (2.215 fichas con SNOMED CT AR):** [`semantiar_ontolex_v2_0_diccionario.csv`](semantiar_ontolex_v2_0_diccionario.csv) · [`repertorio-lexico-rioplatense.csv`](repertorio-lexico-rioplatense.csv)
- **Repositorio fuente:** [https://github.com/manwithbarba/Onto-Lex-SemantIAr](https://github.com/manwithbarba/Onto-Lex-SemantIAr)

> **LICENCIA Y MARCO SNOMED CT® ARGENTINA:** Los **32 creadores** de Onto-Lex 1.9 fueron confirmados el **24 de diciembre de 2026** para la versión **2.0.0**. El aporte léxico original de SemantIAr se distribuye bajo **CC BY-NC 4.0** (uso no comercial; uso comercial sujeto a autorización escrita). **SNOMED®** y **SNOMED CT®** son marcas registradas de SNOMED International; los identificadores SCTID, términos preferidos en español y relaciones jerárquicas `is-a` de la **Edición Argentina (`20260520`, módulo `11000221109`)** se incluyen **únicamente con fines docentes y de investigación científica no comercial** y no quedan relicenciados bajo Creative Commons. El subconjunto sin contenido de terceros se encuentra archivado en Zenodo (`10.5281/zenodo.25605162`).

---

## 1. Resumen cuantitativo verificado (`v2.0.0` · 2026-12-24)

| Componente | Cantidad | Alcance y aclaración |
|---|---:|---|
| Fuente empírica de minería y curación clínica | **104.249 notas** | Notas clínicas desidentificadas de la Historia de Salud Integrada (HSI, Prov. de Buenos Aires); **0 textos clínicos en este repositorio** |
| Fichas canónicas (`semantiar_ontolex_v2_0_diccionario.*`) | **2.215** | `1.128` emitibles en 3 ramas clínicas (`549` Hallazgo clínico, `505` Procedimiento, `74` Fármaco), `323` con código SNOMED CT fuera de las 3 ramas y `764` de solo escritura; `363` agrupan >1 forma original (`361` agrupan >1 fila de origen) |
| Conceptos SNOMED CT® Argentina `20260520` | **1.451 + 233** | `1.451` códigos principales + `233` códigos alternativos activos = **`1.684` SCTIDs únicos activos** (`1.658` núcleo internacional, `21` extensión Argentina `11000221109`, `5` componentes del modelo) |
| Claves del índice documental (`*_indice_consulta.json`) | **4.727** | Incluye siglas, variantes normalizadas y nombres canónicos |
| Reglas operativas ordenadas (`*_reglas_operativas.json`) | **2.569** | `1.043` directas, `498` contextuales, `997` solo escritura y `31` excluidas; incorpora `22` reglas nuevas, `511` con `pistas_por_sentido` y escalas `10/10`, `6/10` y `4/5` restauradas |
| Grafo RDF OntoLex-Lemon / LIME + SHACL (`ontolex/`) | **97.084 tripletas** | Turtle válido enriquecido con `@prefix` (informe final del grupo comunitario Ontology-Lexica del W3C, 10/05/2016; no es Recomendación formal); `pyshacl 0.40.2`, `conforms = true`, **0 violaciones** |
| HL7 FHIR R4 (`fhir/`) | **2.215 / 1.451** | `CodeSystem` (`2.215`), `ValueSet` (`1.451`) y `ConceptMap` hacia SNOMED CT AR `20260520` (`draft`, `experimental: true`, `caseSensitive: true`, `equivalence: "relatedto"`) |
| Propuestas preparatorias de sinónimos (`propuestas_sinonimos/`) | **1.016 filas** | `998` descripciones nuevas requeridas, `16` ya existentes en español (con `descriptionId`) y `2` solo en inglés; **no es un archivo RF2 importable** |
| Grafo completo (`graph/`) | **3.666 / 1.663** | `2.215` fichas + `1.451` conceptos SNOMED CT / `1.451` enlaces `denotes_snomed` + **`212` relaciones `snomed_is_a`** (GraphML con todos los atributos) |
| Portal web editorial offline (`index.html`) | **5 vistas** | *Buscar*, *Probar siglas*, *En cifras*, *Novedades 2.0* y *Mapa · Avanzado*; búsqueda por sigla, concepto o SCTID, modo claro/oscuro, 100 % offline |

---

## 2. Qué cambia en Onto-Lex 2.0.0 respecto de v1.9

1. **Organización por ficha canónica de significado (`2.215` fichas):** sustituye códigos posicionales por identificadores estables (`sct-...` / `olx2-...`), separa tres capas independientes (fichas, índice de `4.727` claves y `2.569` reglas operativas) y documenta por separado los `233` códigos SNOMED CT alternativos activos.
2. **Ampliación curada y preservación de escalas clínicas:** incorpora `22` reglas nuevas, conserva `511` reglas con `pistas_por_sentido` y restaura las escalas `"10/10"`, `"6/10"` y `"4/5"`.
3. **Correcciones de estándares interoperables:** HL7 FHIR R4 con `targetVersion` separada, `status: "draft"`, `experimental: true`, `caseSensitive: true`, `equivalence: "relatedto"` y `ValueSet` de fichas codificadas; reclasificación del antiguo TSV RF2 como tabla preparatoria de `1.016` propuestas de sinónimos; GraphML completo sin pérdida de atributos; y perfil SHACL estricto (`0` violaciones).
4. **Portal web renovado (`index.html`):** incorpora la vista *Novedades 2.0* con la comparación honesta frente a v1.9, búsqueda por SCTID/concepto/sigla, filtro por módulo de extensión argentina (`11000221109`), probador sobre las `2.569` reglas completas y mapa dirigido con relaciones `denotes_snomed` y `snomed_is_a`.

Ver historial completo desde `v1.0` hasta `v2.0.0` en [`CHANGELOG.md`](CHANGELOG.md).

---

## 3. Evaluación comparativa en desarrollo y estado en la tesis doctoral

Sobre **1.544 menciones médicas** de desarrollo (`144` evoluciones: `69` de la Cuarta entrega y `75` de la Quinta; **Oportunidad 2** permanece intacta y sin abrir), manteniendo congelados detectores, exclusiones, selectores y modelos de riesgo:

| Desenlace en desarrollo (1.544 menciones médicas) | Onto-Lex 1.9 | Onto-Lex 2.0.0 | Lectura prudente |
|---|---:|---:|---|
| Menciones localizadas (superposición ≥ 50 %) | 1.050 | 1.052 | 2 menciones más localizadas; diferencia no demostrada |
| Código correcto entre las 50 opciones | 895 | 904 | 9 menciones más con opción disponible (`895 → 902` en `1.050` comunes) |
| **Código exacto en primer lugar** | **660** | **664** | `+6` ganadas, `-2` perdidas (`+0,26` pp; IC 95 % `[-0,13; +0,69]`; `p ≈ 0,289`); **no se demostró superioridad** |
| Error conceptual adjudicado (categoría 5 de 6) | 200 | 197 | 3 menciones menos; diferencia no demostrada |

La comparación evalúa conjuntamente la reorganización por ficha canónica y las `22` reglas nuevas (más una lista de variantes modificada en `R1 R2`), por lo que no aísla causalmente el efecto de la arquitectura. **En la tesis doctoral, Onto-Lex 1.9 (`10.5281/zenodo.25538829`) permanece como configuración primaria sellada.** Más detalles en [`docs/METODOLOGIA_Y_PROCEDENCIA_V2_0.md`](docs/METODOLOGIA_Y_PROCEDENCIA_V2_0.md) y [`docs/DIFERENCIAS_Y_EXCLUSIONES_V2_0.md`](docs/DIFERENCIAS_Y_EXCLUSIONES_V2_0.md).

---

## 4. Estructura del repositorio

| Ruta | Descripción |
|---|---|
| `index.html` | Portal web editorial autocontenido offline de **Onto-Lex · Versión 2.0.0** con **SNOMED CT® Argentina (`20260520`)** |
| `semantiar_ontolex_v2_0_diccionario.json` / `.csv` | Capa 1: `2.215` fichas canónicas completas con `1.451` SCTIDs principales y términos preferidos |
| `repertorio-lexico-rioplatense.csv` | Copia compatible de `semantiar_ontolex_v2_0_diccionario.csv` para enlaces directos previos |
| `semantiar_ontolex_v2_0_indice_consulta.json` | Capa 2: índice documental completo (`4.727` claves normalizadas) |
| `semantiar_ontolex_v2_0_reglas_operativas.json` | Capa 3: `2.569` reglas operativas ordenadas con candidatos SNOMED CT y `pistas_por_sentido` |
| `semantiar_ontolex_v2_0_codigos_alternativos.json` | `233` códigos SNOMED CT alternativos activos documentados aparte |
| `correspondencia_codigos_posicionales_vs_estables.csv` / `.json` | Tabla de trazabilidad entre identificadores posicionales previos y claves estables v2.0.0 |
| `ontolex/` | Grafo Turtle OntoLex-Lemon / LIME enriquecido (`97.084` tripletas), perfil SHACL estricto y reporte `pyshacl` (`0` violaciones) |
| `fhir/` | Recursos HL7 FHIR R4 (`CodeSystem`, `ValueSet`, `ConceptMap` hacia SNOMED CT AR `20260520` y `CodeSystem` de designaciones) |
| `propuestas_sinonimos/` | Tabla preparatoria de `1.016` propuestas de sinónimos verificadas (`16` existentes ES + `1.000` nuevas/EN; no es importación RF2) |
| `graph/` | Grafos completos (`JSON`, `GraphML` completo, `Cytoscape`; `3.666` nodos, `1.663` aristas, `212` `snomed_is_a`) |
| `schemas/` | JSON Schema Draft 2020-12 (`semantiar_ontolex_v2_0.schema.json`) |
| `scripts/reconstruir_local_snomed_ar.py` | Rutina de reconstrucción local complementaria al depósito limpio en Zenodo (`10.5281/zenodo.25605162`) |
| `docs/` | Metodología y procedencia, diferencias documentadas, guía de interoperabilidad y política de privacidad |
| `LICENSE`, `NOTICE`, `CHANGELOG.md`, `CITATION.cff`, `.zenodo.json`, `datapackage.json`, `version_manifest.json`, `CHECKSUMS.sha256` | Condiciones de uso, historial, citación, metadatos FAIR y sumas SHA-256 |

---

## 5. Verificación de integridad y uso offline

- **Consulta sin conexión:** descargue `index.html` y ábralo directamente en cualquier navegador moderno.
- **Verificación de integridad SHA-256:**
  ```bash
  sha256sum -c CHECKSUMS.sha256
  ```
- **Guía programática (Python, JSON Schema, RDF/SHACL, FHIR, GraphML):** consulte [`docs/GUIA_INTEROPERABILIDAD_ESTANDARES.md`](docs/GUIA_INTEROPERABILIDAD_ESTANDARES.md).

---

## 6. Equipo y autoría confirmada (32 integrantes)

Créditos confirmados el 24 de diciembre de 2026 en continuidad con Onto-Lex 1.9 (`10.5281/zenodo.25538829`) y publicados en Zenodo 2.0.0 (`10.5281/zenodo.25605162`):

| # | Integrante | Afiliación | ORCID |
|---:|---|---|---|
| 1 | Sánchez Viamonte, Julián | Universidad Nacional de La Plata — Proyecto SemantIAr | [`0000-0003-2000-0545`](https://orcid.org/0000-0003-2000-0545) |
| 2 | López Osornio, Alejandro | Especialista SNOMED CT | — |
| 3 | Alaimo, Federico | HIGA San Martín de La Plata | — |
| 4 | Alfici, Hugo David | Hospital Madariaga, Posadas, Misiones | — |
| 5 | Arce, Mariana Brenda | Médica | — |
| 6 | Arcajo, Walter | Ministerio de Salud de Río Negro | — |
| 7 | Bocanegra, Maria Florencia | Mediline, Mendoza, Argentina | — |
| 8 | Braun, Bárbara | Sanatorio de la Trinidad Palermo | — |
| 9 | Carral, Pilar | Hospital Municipal de Agudos "Dr. Leónidas Lucero" | — |
| 10 | Castelli, Juan Manuel | Instituto de Salud Comunitaria - Universidad Nacional de Hurlingham | — |
| 11 | Dominguez, Mariangeles | Médica, Hospital Durand | — |
| 12 | Esains, Alan Joshua | Lic. en Nutrición, UNMdP | — |
| 13 | Farré, Micaela | Médica, Universidad Barceló | — |
| 14 | Feldman, Carina | Médica, Sunchales | — |
| 15 | Gómez, Daniela Soledad | Facultad de Medicina, UNC | — |
| 16 | Gonzalez, Francisco | Salud Digital de la PBA | — |
| 17 | Gonzalez, Rodrigo Martin | Médico, Hospital Paroissien | — |
| 18 | Ilundain, María | Médica Intensivista, Uruguay | — |
| 19 | Mariscal, Emiliano | Facultad de Medicina, UNMdP | — |
| 20 | Milone, María Caterina | Médica, Carrera de Medicina, Universidad Nacional de la Patagonia San Juan Bosco | — |
| 21 | Nafissi, Liliana | Farmacéutica, Dirección de Salud Digital, Mendoza | — |
| 22 | Peña, María Elena | Sanatorio Güemes | — |
| 23 | Piazza, Emilce | Salud pública, PAMI | — |
| 24 | Ortiz, Lucia | Especialista en Cardiología, Doctora en Ciencias Médicas, UNLP | — |
| 25 | Rey, Maria Soledad | Dirección Provincial de Gestión de la Información, Neuquén | — |
| 26 | Sanchez Thomas, Diego | Hospital Italiano de Buenos Aires | — |
| 27 | Skramowskyj, Luisa A. | Clínica y Maternidad Suizo Argentina | — |
| 28 | Stagnaro, Juan Pablo | Facultad de Ciencias Médicas, UNLP | — |
| 29 | Stavile, Rodolfo Nicolas | HIGA San Martín de La Plata | — |
| 30 | Toledo, María | OSSEG | — |
| 31 | Vazquez Cerro, Rocio Milagros | FLENI Belgrano | — |
| 32 | Bitler, Julieta | Dirección General de Información Sanitaria (DGSISAN) Gobierno de la Ciudad de Buenos Aires | — |

---

## 7. Citación y licencia

- **Aporte propio SemantIAr:** **CC BY-NC 4.0** ([`LICENSE`](LICENSE)).
- **SNOMED CT® Edición Argentina (`20260520`):** uso estrictamente docente y de investigación científica no comercial sujeto a las condiciones de SNOMED International y del Centro Nacional de Referencia ([`NOTICE`](NOTICE)).
- **Cómo citar:** consulte [`CITATION.cff`](CITATION.cff) o [`.zenodo.json`](.zenodo.json).
