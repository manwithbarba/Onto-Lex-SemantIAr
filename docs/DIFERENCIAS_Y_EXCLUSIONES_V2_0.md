# Diferencias documentadas, códigos alternativos y decisiones — Onto-Lex 2.0.0 (uso local)

- **Conciliación:** `15` asociaciones solo en vista canónica, `579` solo en reglas operativas (`19` sin coincidencia sin espacios) y `233` códigos alternativos activos (`semantiar_ontolex_v2_0_codigos_alternativos.json`). Detalle en `docs/diferencias_por_significado.json` (`458` códigos).
- **Nueve claves discrepantes (`ASS`, `COL`, `MOE`, `RHA+`, `RHA++`, `StO2`, `T4`, `TGO`, `TGP`):** conservadas sin asignaciones nuevas; sin cambios de comportamiento entre `v1.9` y `v2.0.0` en desarrollo.
- **`IP-ABBR-0686` (`R1 R2`):** variantes `['R1', 'R2'] -> []`, modo `lexical_only`, `0` emisiones.
- **`Fosf`:** solo escritura (`SIGNIFICADO_0270`, `OLX2-P400-043#S1`).
- **`D3`:** lectura sin código (`SIGNIFICADO_0674`, `OLX2-P400-059#S2`) separada de medición aprobada (`OLX2-P400-059#S1`, `105029001`).
- **Dos pérdidas exactas observadas en desarrollo:** `OLX2-P400-026#S1` (`171121004` -> `165815009`) y `OLX2-P400-014#S1` (`300376000` -> `1141824005`). No corregidas en esta tarea.
- **Restauración de pistas de escala clínica:** `"10/10"` restaurado en `V11-INS-036` y `V13-DIR-0011` (`lexical_only`), con paridad exacta frente a `corrida1/runtime_validado.json`.
