# SemantIAr · Repertorio léxico rioplatense (`OntoLex v1.5.4`)

Repertorio interactivo de siglas y formas breves del español clínico rioplatense para docencia e investigación, con sus expansiones, variantes de escritura, pistas de contexto y vínculos verificados hacia **SNOMED CT® Edición Argentina**.

- **Explorar en línea (GitHub Pages):** https://manwithbarba.github.io/Onto-Lex-SemantIAr/
- **Ejemplo directo por concepto SNOMED CT (*medición de fosfatasa alcalina*):** https://manwithbarba.github.io/Onto-Lex-SemantIAr/?sctid=88810008
- **Ejemplo directo por sigla polisémica (`FA`):** https://manwithbarba.github.io/Onto-Lex-SemantIAr/?entry=SEM-0385
- **Descargar repertorio completo en CSV (UTF-8):** https://manwithbarba.github.io/Onto-Lex-SemantIAr/repertorio-lexico-rioplatense.csv

## Alcance y cifras verificadas (`v1.5.4-depurado`, 26/11/2026)

Esta edición consolida la depuración terminológica y ontológica de **OntoLex v1.5.4** junto con la revisión integral de su interfaz de consulta:

- **`2.196` entradas curadas** de siglas y formas breves ($\ge 2$ caracteres; se excluyen entradas de una sola letra y palabras completas no abreviadas):
  - `1.081` con código directo de SNOMED CT.
  - `527` dependientes del contexto clínico (con pistas favorables, excluyentes y criterio de abstención ante ambigüedad).
  - `557` conservadas como expansión léxica sin código autónomo (vías de administración, unidades y abreviaturas estructurales).
  - `31` exclusiones editoriales explícitas.
- **`1.341` conceptos activos de SNOMED CT** restringidos estrictamente a las tres ramas clínicas del proyecto (*Hallazgo clínico*, *Procedimiento* y *Producto farmacéutico / biológico*), acompañados por **`86` categorías superiores puente** (`snomed_ancestor`), conformando un grafo conexo y acíclico de **`3.637` nodos y `4.608` relaciones** organizado en **`14` temas clínicos**.

## Cuatro vistas de consulta

1. **Concepto y significados:** separa visualmente la jerarquía ontológica (conceptos más generales arriba y más específicos abajo) de las expresiones léxicas asociadas y sus condiciones de uso (*sentido preferido*, *aceptable* o *según contexto*).
2. **Explorar temas:** presenta un resumen navegable de los `14` temas clínicos con filtros visibles y listas paginadas sincronizadas con el lienzo.
3. **Conectar términos:** muestra recorridos explicados paso a paso priorizando vínculos léxico-ontológicos de SNOMED CT antes de recurrir a la pertenencia temática compartida.
4. **Probar un texto:** demostración local sobre oraciones ficticias que identifica formas escritas del repertorio y exhibe sus sentidos posibles sin enviar texto a servidores externos ni realizar interpretación clínica automática.

## Uso sin conexión y estructura de archivos

- `index.html`: aplicación web estática autónoma. Puede descargarse y abrirse directamente en cualquier navegador moderno sin servidor ni conexión a internet (incluye embebidos tanto el grafo completo como el archivo CSV descargable).
- `repertorio-lexico-rioplatense.csv`: tabla plana en UTF-8 con una fila por entrada (`2.196` registros); las columnas de variantes, vínculos a SNOMED CT y condiciones de contexto se expresan en JSON válido.
- `LICENSE`: licencia **Creative Commons Atribución 4.0 Internacional (CC BY 4.0)** para los materiales propios del proyecto SemantIAr (Universidad Nacional de La Plata) y avisos obligatorios de propiedad intelectual sobre SNOMED CT® y uso exclusivo en docencia e investigación.
