# Guía de uso e interoperabilidad — Onto-Lex 2.0.0 (con SNOMED CT® Argentina 20260520)

Todos los archivos usan UTF-8 y saltos de línea LF. Las comprobaciones locales no sustituyen un validador oficial externo de HL7 FHIR R4 ni un servidor terminológico. El contenido SNOMED CT® Argentina (`20260520`) se incluye únicamente con fines docentes y de investigación científica no comercial.

## 1. Validación JSON Schema (Draft 2020-12)
```python
import json, jsonschema
from pathlib import Path

dicc = json.loads(Path("semantiar_ontolex_v2_0_diccionario.json").read_text(encoding="utf-8"))
schema = json.loads(Path("schemas/semantiar_ontolex_v2_0.schema.json").read_text(encoding="utf-8"))
jsonschema.validate(instance=dicc, schema=schema)
print("Fichas válidas:", len(dicc["concepts"]))
```

## 2. Validación RDF OntoLex-Lemon / LIME + SHACL estricto
```python
import pyshacl, rdflib

g = rdflib.Graph().parse("ontolex/semantiar_ontolex_ar_v2_0_enriquecido.ttl", format="turtle")
sh = rdflib.Graph().parse("ontolex/perfil_v2_0_estricto.shacl.ttl", format="turtle")
conforms, _, report = pyshacl.validate(g, shacl_graph=sh, inference="none")
assert conforms, report
print("Tripletas verificadas:", len(g))
```

## 3. HL7 FHIR R4 (experimental)
- `fhir/fhir_codesystem_semantiar_ar_v2_0.json`: `CodeSystem` (`status: "draft"`, `experimental: true`, `caseSensitive: true`, `2.215` conceptos indexados por `stable_id`).
- `fhir/fhir_valueset_fichas_codificadas_v2_0.json`: `ValueSet` con las `1.451` fichas codificadas.
- `fhir/fhir_conceptmap_snomed_ar_v2_0.json`: `ConceptMap` hacia `http://snomed.info/sct` (`targetVersion: http://snomed.info/sct/11000221109/version/20260520`, `equivalence: "relatedto"`, `1.128` emitibles en 3 ramas + `323` fuera de alcance).
- `fhir/fhir_codesystem_designation_use_v2_0.json`: `CodeSystem` auxiliar de usos de designación.

## 4. Propuestas preparatorias de sinónimos
- `propuestas_sinonimos/semantiar_propuestas_sinonimos_snomed_ar_v2_0.tsv`: `1.016` filas cotejadas contra SNOMED CT® Argentina `20260520`. **No es un archivo RF2 importable.** Separa en archivos dedicados las `16` coincidencias exactas en español (`sinonimos_existentes_en_snomed_ar_20260520.tsv`) y las `1.000` propuestas nuevas o solo en inglés (`propuestas_descripciones_nuevas_snomed_ar_v2_0.tsv`).

## 5. Grafos
- `graph/semantiar_ontolex_v2_0_grafo.json`, `graph/semantiar_ontolex_v2_0_grafo.graphml` (todos los atributos preservados) y `graph/semantiar_ontolex_v2_0_cytoscape.json`: `3.666` nodos (`2.215` fichas canónicas + `1.451` conceptos SNOMED CT), `1.663` aristas (`1.451` `denotes_snomed` + `212` `snomed_is_a`).
