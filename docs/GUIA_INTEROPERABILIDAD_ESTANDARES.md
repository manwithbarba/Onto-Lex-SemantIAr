# Guía de interoperabilidad y consumo programático — Onto-Lex v1.9

Todos los artefactos del paquete utilizan codificación **UTF-8**, formato determinista y referencias oficiales a **SNOMED CT® Edición Argentina (`20260520`)**.

## 1. Consumo en Python (CSV / JSON y validación con JSON Schema)

```python
import json
import jsonschema
from pathlib import Path

dicc = json.loads(Path("semantiar_ontolex_v1_9_diccionario.json").read_text(encoding="utf-8"))
schema = json.loads(Path("schemas/semantiar_ontolex_v1_9.schema.json").read_text(encoding="utf-8"))
jsonschema.validate(instance=dicc, schema=schema)

print(dicc["resource_title"], "-> entradas:", len(dicc["entries"]), "sentidos:", dicc["counts"]["total_senses"])
```

## 2. Validación RDF / W3C OntoLex-Lemon + SKOS-XL + SHACL

```python
import rdflib
import pyshacl

g = rdflib.Graph().parse("ontolex/semantiar_ontolex_ar_v1_9.ttl", format="turtle")
shapes = rdflib.Graph().parse("ontolex/shapes_v1_9.shacl.ttl", format="turtle")
conforms, _, report_text = pyshacl.validate(g, shacl_graph=shapes, inference="none")
assert conforms, report_text
print("Tripletas verificadas:", len(g))
```

### Consulta SPARQL de ejemplo (formas breves polisémicas emitibles)

```sparql
PREFIX ontolex: <http://www.w3.org/ns/lemon/ontolex#>
PREFIX semantiar: <https://w3id.org/semantiar/ontolex-ar#>

SELECT ?forma (COUNT(DISTINCT ?sense) AS ?n_sentidos)
WHERE {
  ?entry a ontolex:LexicalEntry ;
         ontolex:canonicalForm/ontolex:writtenRep ?forma ;
         ontolex:sense ?sense .
  ?sense semantiar:isEmittable true .
}
GROUP BY ?forma
HAVING (COUNT(DISTINCT ?sense) >= 2)
ORDER BY DESC(?n_sentidos) ?forma
```

## 3. Recursos HL7 FHIR R4

- `fhir/fhir_codesystem_semantiar_ar.json`: `CodeSystem` con las `2.554` entradas léxicas, expansiones canónicas, variantes y patrones ortográficos (`clinical_ar_v1` y `ES2018`).
- `fhir/fhir_conceptmap_snomed_ar.json`: `ConceptMap` separado en dos grupos explícitos mediante la extensión `mapping-scope`:
  1. `emitible_3j`: `1.528` mapeos emitibles hacia conceptos activos de las 3 ramas clínicas de SNOMED CT Argentina `20260520`.
  2. `fuera_de_alcance_3j_no_emitible`: `360` mapeos documentados hacia conceptos activos de otras ramas (no emitibles).

## 4. Candidato SNOMED CT RF2 (`es-AR`)

- `rf2/rf2_candidate_language_refset_ar.tsv` reúne `1.039` filas correspondientes exclusivamente a formas breves unívocas (`direct`, 1 sentido activo emitible, sin requerimiento de contexto y con respaldo de decisión trazable).
- Las primeras 7 columnas siguen la estructura estándar de Language Refset RF2 (`id`, `effectiveTime`, `active`, `moduleId`, `refsetId`, `referencedComponentId`, `acceptabilityId`); las columnas adicionales proveen trazabilidad editorial y de validación.

## 5. Análisis de grafos (`graph/`)

- **Gephi / yEd / NetworkX:** importar `graph/semantiar_ontolex_grafo.graphml`.
- **Cytoscape:** importar `graph/semantiar_ontolex_cytoscape.json`.
- **Procesamiento nativo:** leer `graph/semantiar_grafo_conocimiento.json`.
