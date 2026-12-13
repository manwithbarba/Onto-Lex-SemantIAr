# Política de privacidad, seguridad y verificación — Onto-Lex v1.9

## 1. Ausencia verificada de datos clínicos

- Este paquete distribuye **exclusivamente conocimiento terminológico y editorial**: abreviaturas, formas breves, variantes ortográficas, expansiones canónicas, pistas léxicas contextuales, identificadores SNOMED CT® y metadatos estructurales.
- Contiene **0 fragmentos de evoluciones médicas**, **0 textos narrativos de historias clínicas**, **0 datos identificables de pacientes** y **0 frecuencias individuales de cohortes privadas o reservadas**.
- Las secuencias breves incluidas en la pestaña interactiva de prueba de `index.html` son listas sintéticas neutras de siglas para verificar expresiones regulares en el navegador, sin datos de pacientes.

## 2. Ausencia verificada de claves, credenciales y rutas locales

- El paquete fue auditado de forma automatizada antes de su empaquetado para garantizar:
  - **0 archivos de entorno o credenciales** (`.env`, `.key`, `.pem`, `.p12`, `.sqlite`, `.db`, `.dump`, `.sql`).
  - **0 claves de API, tokens de acceso, contraseñas o cadenas de conexión** a bases de datos.
  - **0 rutas locales del equipo de desarrollo** y **0 referencias a carpetas privadas o cohortes ciegas**.
- Se incluye un archivo `.gitignore` preventivo para evitar incorporar accidentalmente archivos de configuración locales o secretos en futuras actualizaciones del repositorio.

## 3. Licencia dual

- **Materiales propios de SemantIAr (UNLP):** distribuidos bajo **Creative Commons Atribución 4.0 Internacional (CC BY 4.0)**.
- **SNOMED CT®:** marca registrada de SNOMED International. Los códigos y términos preferidos de SNOMED CT® Edición Argentina (`20260520`) se incluyen únicamente con fines de interoperabilidad terminológica, docencia e investigación científica reproducible.
