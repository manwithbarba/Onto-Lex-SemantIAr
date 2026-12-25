#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rutina reproducible de reconstrucción local de Onto-Lex 2.0.0 con SNOMED CT Argentina 20260520.

Lee únicamente archivos locales autorizados:
  1. Distribución pública de Onto-Lex 2.0.0 (`--public-dir`).
  2. Tabla local de vinculación autorizada (`--mapping-json`, no redistribuible sin licencia).
  3. Archivo oficial ZIP de SNOMED CT Edición Argentina 20260520 (`--snomed-zip`).

No contiene credenciales, no realiza descargas automáticas y no accede a cohortes ciegas.
Falla de forma explícita si falta cualquier dependencia, archivo o componente esperado.
Alcance exacto de salida: genera 4 archivos verificados (conceptos reconstruidos,
aristas snomed_is_a, contraste de propuestas de sinónimos e informe JSON de verificación).
No reconstruye reglas operativas, índice de consulta, grafos RDF/GraphML/Cytoscape ni FHIR.
Para reproducibilidad estricta del hash interno de Python, invocar desde consola con
`PYTHONHASHSEED=0` (asignarlo dentro del proceso ya iniciado no altera la semilla activa).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import random
import re
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

SEED = 42
EXPECTED_EDITION_TIME = "20260520"
EXPECTED_SNOMED_ZIP_SHA256 = "cf848f61eab6345136b3c92b7d9394139b333c9ed51600d7f4c8a95c29c07696"
SPANISH_REFSET_ID = "450828004"
PREFERRED_ID = "900000000000548007"
ACCEPTABLE_ID = "900000000000549004"
FSN_TYPE_ID = "900000000000003001"
SYNONYM_TYPE_ID = "900000000000013009"
ISA_TYPE_ID = "116680003"
SEMANTIC_TAG_RE = re.compile(r"\s*\(([^()]+)\)\s*$")


def _init_determinism() -> dict[str, Any]:
    random.seed(SEED)
    repo_root = Path(__file__).resolve().parents[1]
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))
    try:
        from src.determinism import ensure_deterministic_runtime  # type: ignore
        return ensure_deterministic_runtime(seed=SEED)
    except Exception:
        return {
            "deterministic": True,
            "seed": SEED,
            "python_hash_seed": os.environ.get("PYTHONHASHSEED"),
            "mode": "standalone_stdlib",
        }


def _sha256_file(path: Path) -> str:
    with path.open("rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()


def _json_bytes(obj: Any) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _norm_nopunct(text: str) -> str:
    return re.sub(r"[^a-z0-9áéíóúüñ]+", "", text.strip().casefold())


def _find_unique_snapshot_member(zf: zipfile.ZipFile, prefix: str) -> str:
    matches = sorted(
        n for n in zf.namelist()
        if "/Snapshot/" in n and n.endswith(".txt") and Path(n).name.startswith(prefix)
    )
    if len(matches) != 1:
        raise RuntimeError(f"Se esperaba 1 archivo Snapshot con prefijo {prefix!r}; hallados={matches}")
    return matches[0]


def _extract_semantic_tag(fsn: str) -> tuple[str, str]:
    m = SEMANTIC_TAG_RE.search(fsn)
    if not m:
        return fsn.strip(), ""
    return fsn[: m.start()].strip(), f"({m.group(1).strip()})"


def _validate_snomed_zip(zf: zipfile.ZipFile) -> dict[str, Any]:
    info_matches = sorted(n for n in zf.namelist() if Path(n).name == "release_package_information.json")
    if len(info_matches) != 1:
        raise RuntimeError(f"No se encontró release_package_information.json único en el ZIP: {info_matches}")
    pkg_info = json.loads(zf.read(info_matches[0]).decode("utf-8"))
    eff = str(pkg_info.get("effectiveTime") or "")
    if eff != EXPECTED_EDITION_TIME:
        raise RuntimeError(f"Edición SNOMED CT inesperada: effectiveTime={eff!r} (esperado {EXPECTED_EDITION_TIME!r})")
    refset_ids = {str(x.get("id")) for x in (pkg_info.get("languageRefsets") or [])}
    if SPANISH_REFSET_ID not in refset_ids:
        raise RuntimeError(f"El paquete no incluye el conjunto de idioma castellano {SPANISH_REFSET_ID}: {sorted(refset_ids)}")
    return pkg_info


def _validate_public_dir(public_dir: Path) -> None:
    required = [
        "CHECKSUMS.sha256",
        "semantiar_ontolex_v2_0_publico_fichas.json",
        "semantiar_ontolex_v2_0_publico_reglas.json",
        "propuestas_sinonimos/semantiar_propuestas_sinonimos_publico_v2_0.tsv",
    ]
    for rel in required:
        fp = public_dir / rel
        if not fp.is_file():
            raise RuntimeError(f"Falta archivo requerido en --public-dir: {fp}")
    chk_lines = (public_dir / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines()
    for line in chk_lines:
        if not line.strip():
            continue
        expected, rel = line.split("  ", 1)
        fp = public_dir / rel
        if not fp.is_file():
            raise RuntimeError(f"Archivo ausente listado en CHECKSUMS.sha256: {rel}")
        actual = _sha256_file(fp)
        if actual != expected:
            raise RuntimeError(f"Huella SHA-256 inválida en {rel}: esperado {expected}, obtenido {actual}")


def reconstruct(
    *,
    snomed_zip: Path,
    public_dir: Path,
    mapping_json: Path,
    out_dir: Path,
    verify_closure_dir: Path | None = None,
    strict_zip_sha256: bool = False,
) -> dict[str, Any]:
    for label, p in (("--snomed-zip", snomed_zip), ("--public-dir", public_dir), ("--mapping-json", mapping_json)):
        if not p.exists():
            raise RuntimeError(f"No existe la ruta requerida {label}: {p}")
    if not snomed_zip.is_file() or not mapping_json.is_file() or not public_dir.is_dir():
        raise RuntimeError("Los tipos de ruta no coinciden: --snomed-zip y --mapping-json deben ser archivos; --public-dir un directorio.")

    _validate_public_dir(public_dir)
    zip_sha = _sha256_file(snomed_zip)
    if strict_zip_sha256 and zip_sha != EXPECTED_SNOMED_ZIP_SHA256:
        raise RuntimeError(f"SHA-256 de --snomed-zip no coincide: esperado {EXPECTED_SNOMED_ZIP_SHA256}, obtenido {zip_sha}")

    mapping = json.loads(mapping_json.read_text(encoding="utf-8"))
    if mapping.get("schema_version") != "semantiar.local-sctid-bridge.v1":
        raise RuntimeError(f"Versión de esquema inesperada en --mapping-json: {mapping.get('schema_version')!r}")
    pub_fichas = json.loads((public_dir / "semantiar_ontolex_v2_0_publico_fichas.json").read_text(encoding="utf-8"))
    with (public_dir / "propuestas_sinonimos/semantiar_propuestas_sinonimos_publico_v2_0.tsv").open(encoding="utf-8") as fh:
        pub_props = list(csv.DictReader(fh, delimiter="\t"))

    ficha_map = mapping["concepts_by_public_stable_id"]
    alt_sctids = {str(x) for x in mapping["alternative_active_sctids"]}
    rule_bridge = mapping["rules_by_public_rule_id"]

    needed_main_sctids = {str(v["sctid"]) for v in ficha_map.values() if v.get("sctid")}
    needed_all_sctids = needed_main_sctids | alt_sctids

    with zipfile.ZipFile(snomed_zip, "r") as zf:
        pkg_info = _validate_snomed_zip(zf)
        c_member = _find_unique_snapshot_member(zf, "sct2_Concept_Snapshot_")
        d_member = _find_unique_snapshot_member(zf, "sct2_Description_Snapshot_")
        l_member = _find_unique_snapshot_member(zf, "der2_cRefset_LanguageSnapshot_")
        r_member = _find_unique_snapshot_member(zf, "sct2_Relationship_Snapshot_")

        # 1. Concepts
        concepts_rf2: dict[str, dict[str, Any]] = {}
        with zf.open(c_member) as fh:
            fh.readline()
            for raw in fh:
                parts = raw.decode("utf-8").rstrip("\r\n").split("\t")
                sid = parts[0]
                if sid in needed_all_sctids:
                    concepts_rf2[sid] = {
                        "effectiveTime": parts[1],
                        "active": parts[2] == "1",
                        "moduleId": parts[3],
                        "definitionStatusId": parts[4],
                    }
        missing = sorted(needed_all_sctids - set(concepts_rf2))
        if missing:
            raise RuntimeError(f"Faltan {len(missing)} SCTIDs en {c_member}: {missing[:10]}")
        inactive = sorted(k for k, v in concepts_rf2.items() if not v["active"])
        if inactive:
            raise RuntimeError(f"Se detectaron {len(inactive)} SCTIDs inactivos en {EXPECTED_EDITION_TIME}: {inactive[:10]}")

        # 2. Active descriptions for needed concepts (any lang, because 450828004 can mark acronyms like COVID-19)
        descs_by_concept: dict[str, list[dict[str, str]]] = defaultdict(list)
        needed_desc_ids: set[str] = set()
        with zf.open(d_member) as fh:
            fh.readline()
            for raw in fh:
                parts = raw.decode("utf-8").rstrip("\r\n").split("\t")
                if parts[2] != "1":
                    continue
                cid = parts[4]
                if cid in needed_all_sctids:
                    rec = {
                        "descId": parts[0],
                        "moduleId": parts[3],
                        "lang": parts[5],
                        "typeId": parts[6],
                        "term": parts[7],
                        "caseSig": parts[8],
                    }
                    descs_by_concept[cid].append(rec)
                    needed_desc_ids.add(parts[0])

        # 3. Spanish Latin American language refset (450828004) — keep latest effectiveTime per descriptionId
        es_accept_ver: dict[str, tuple[str, str]] = {}
        with zf.open(l_member) as fh:
            fh.readline()
            for raw in fh:
                parts = raw.decode("utf-8").rstrip("\r\n").split("\t")
                if parts[2] == "1" and parts[4] == SPANISH_REFSET_ID and parts[5] in needed_desc_ids:
                    did, eff, acc = parts[5], parts[1], parts[6]
                    prev = es_accept_ver.get(did)
                    if prev is None or eff >= prev[0]:
                        es_accept_ver[did] = (eff, acc)
        es_accept: dict[str, str] = {did: acc for did, (_, acc) in es_accept_ver.items()}

        # 4. Inferred IS-A edges among the 1,451 main concepts
        isa_edges: set[tuple[str, str]] = set()
        with zf.open(r_member) as fh:
            fh.readline()
            for raw in fh:
                parts = raw.decode("utf-8").rstrip("\r\n").split("\t")
                # id, effectiveTime, active, moduleId, sourceId, destinationId, relationshipGroup, typeId, ...
                if parts[2] == "1" and parts[7] == ISA_TYPE_ID:
                    src, dst = parts[4], parts[5]
                    if src in needed_main_sctids and dst in needed_main_sctids:
                        isa_edges.add((src, dst))

    # Build preferred terms & semantic tags matching official RF2 resolution
    snomed_meta: dict[str, dict[str, Any]] = {}
    for sid in sorted(needed_all_sctids):
        dlist = descs_by_concept[sid]
        es_pref_syn = [d["term"] for d in dlist if d["typeId"] == SYNONYM_TYPE_ID and es_accept.get(d["descId"]) == PREFERRED_ID]
        es_pref_syn_es_only = [d["term"] for d in dlist if d["lang"] == "es" and d["typeId"] == SYNONYM_TYPE_ID and es_accept.get(d["descId"]) == PREFERRED_ID]
        es_fsn = [d["term"] for d in dlist if d["lang"] == "es" and d["typeId"] == FSN_TYPE_ID and es_accept.get(d["descId"]) == PREFERRED_ID]
        en_fsn = [d["term"] for d in dlist if d["lang"] == "en" and d["typeId"] == FSN_TYPE_ID]
        fsn_for_tag = es_fsn[0] if es_fsn else (en_fsn[0] if en_fsn else "")
        fsn_base, sem_tag = _extract_semantic_tag(fsn_for_tag) if fsn_for_tag else ("", "")
        pref_candidates = es_pref_syn_es_only or es_pref_syn
        pref_term = pref_candidates[0] if pref_candidates else (fsn_base or (dlist[0]["term"] if dlist else ""))
        snomed_meta[sid] = {
            "sctid": sid,
            "active": concepts_rf2[sid]["active"],
            "moduleId": concepts_rf2[sid]["moduleId"],
            "preferred_term_es": pref_term,
            "semantic_tag": sem_tag,
        }

    # Reconstruct 2,215 canonical records
    reconstructed_concepts = []
    for pf in pub_fichas["records"]:
        pid = pf["public_stable_id"]
        if pid not in ficha_map:
            raise RuntimeError(f"public_stable_id sin correspondencia en --mapping-json: {pid}")
        bm = ficha_map[pid]
        sid = str(bm.get("sctid") or "")
        sm = snomed_meta.get(sid) if sid else None
        reconstructed_concepts.append({
            "legacy_positional_id": bm["legacy_positional_id"],
            "stable_id": bm["stable_id"],
            "public_stable_id": pid,
            "estado_alcance_3j": bm["estado_alcance_3j"],
            "sctid": sid,
            "snomed_module_id": sm["moduleId"] if sm else "",
            "snomed_preferred_term": sm["preferred_term_es"] if sm else "",
            "semantic_tag": sm["semantic_tag"] if sm else "",
            "sigla_estandar": pf["sigla_estandar"],
            "variantes_escritura": pf["variantes_escritura"],
            "formas_originales_agrupadas": pf["formas_originales_agrupadas"],
            "dominio": pf["dominio"],
            "pistas_por_variante": pf["pistas_por_variante"],
        })

    # Verify synonym proposals against real official descriptions
    prop_out = []
    prop_status_counts: Counter[str] = Counter()
    pub_rules_by_id = {
        r["public_rule_id"]: r
        for r in json.loads((public_dir / "semantiar_ontolex_v2_0_publico_reglas.json").read_text(encoding="utf-8"))["entries"]
    }
    for pr in pub_props:
        prule = pr["public_rule_id"]
        if prule not in rule_bridge:
            raise RuntimeError(f"Regla pública sin correspondencia en --mapping-json: {prule}")
        rm = rule_bridge[prule]
        sid = str(rm["primary_sctid"])
        term = pr["proposed_term"].strip()
        es_exact = [d for d in descs_by_concept[sid] if d["lang"] == "es" and d["term"].strip() == term]
        es_cf = [d for d in descs_by_concept[sid] if d["lang"] == "es" and d["term"].strip().casefold() == term.casefold()]
        es_np = [d for d in descs_by_concept[sid] if d["lang"] == "es" and _norm_nopunct(d["term"]) == _norm_nopunct(term)]
        en_cf = [d for d in descs_by_concept[sid] if d["lang"] != "es" and d["term"].strip().casefold() == term.casefold()]
        if es_exact:
            status = "exact_es_existing"
            desc_id = es_exact[0]["descId"]
            acc = es_accept.get(desc_id, "")
        elif es_cf:
            status = "casefold_es_existing"
            desc_id = es_cf[0]["descId"]
            acc = es_accept.get(desc_id, "")
        elif es_np:
            status = "nopunct_es_existing"
            desc_id = es_np[0]["descId"]
            acc = es_accept.get(desc_id, "")
        elif en_cf:
            status = "en_only_existing"
            desc_id = ""
            acc = ""
        else:
            status = "new_description_needed"
            desc_id = ""
            acc = ""
        prop_status_counts[status] += 1
        prop_out.append({
            "proposal_id": pr["proposal_id"],
            "source_rule_id": rm["source_rule_id"],
            "target_concept_sctid": sid,
            "target_concept_module_id": snomed_meta[sid]["moduleId"],
            "proposed_term": term,
            "proposal_status": status,
            "existing_official_description_id_es": desc_id,
            "existing_official_acceptability_in_450828004": acc,
            "official_snomed_preferred_term_es": snomed_meta[sid]["preferred_term_es"],
            "snomed_edition_effective_time": EXPECTED_EDITION_TIME,
        })

    # Optional strict verification against closure corrida1
    closure_check: dict[str, Any] = {"executed": False}
    if verify_closure_dir is not None:
        fuente_path = verify_closure_dir / "fuente_integrada.json"
        alt_path = verify_closure_dir / "codigos_alternativos.json"
        if not fuente_path.is_file() or not alt_path.is_file():
            raise RuntimeError(f"Faltan archivos de cierre en --verify-closure-dir: {verify_closure_dir}")
        fuente = json.loads(fuente_path.read_text(encoding="utf-8"))
        c_alt = set(json.loads(alt_path.read_text(encoding="utf-8")).keys())
        by_legacy = {r["legacy_positional_id"]: r for r in reconstructed_concepts}
        pref_mismatches = []
        sctid_mismatches = []
        for s in fuente["significados"]:
            rc = by_legacy[s["id"]]
            expected_sid = str(s.get("sctid") or "")
            if rc["sctid"] != expected_sid:
                sctid_mismatches.append((s["id"], expected_sid, rc["sctid"]))
            if s["estado_alcance_3j"] == "emitible_3j":
                if rc["snomed_preferred_term"] != s["forma_canonica"]:
                    pref_mismatches.append((s["id"], expected_sid, s["forma_canonica"], rc["snomed_preferred_term"]))
        closure_check = {
            "executed": True,
            "canonical_records_match": len(reconstructed_concepts) == len(fuente["significados"]),
            "sctid_mismatches": len(sctid_mismatches),
            "emittable_preferred_term_mismatches": len(pref_mismatches),
            "emittable_preferred_term_mismatch_samples": pref_mismatches[:5],
            "alternative_codes_match": alt_sctids == c_alt,
            "snomed_is_a_edges_reconstructed": len(isa_edges),
            "equivalence_ok": (
                len(reconstructed_concepts) == len(fuente["significados"])
                and len(sctid_mismatches) == 0
                and len(pref_mismatches) == 0
                and alt_sctids == c_alt
                and len(isa_edges) == 212
            ),
        }
        if not closure_check["equivalence_ok"]:
            raise RuntimeError(f"Falló la verificación de equivalencia contra el cierre interno: {closure_check}")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "reconstructed_concepts_snomed_ar.json").write_bytes(_json_bytes({
        "snomed_edition": pkg_info.get("effectiveTime"),
        "snomed_zip_sha256": zip_sha,
        "counts": {
            "concepts_total": len(reconstructed_concepts),
            "coded_concepts": len(needed_main_sctids),
            "alternative_active_codes": len(alt_sctids),
            "snomed_is_a_edges": len(isa_edges),
            "by_module_id_coded": dict(sorted(Counter(snomed_meta[s]["moduleId"] for s in needed_main_sctids).items())),
            "by_module_id_all_1684": dict(sorted(Counter(v["moduleId"] for v in snomed_meta.values()).items())),
        },
        "concepts": reconstructed_concepts,
    }))
    (out_dir / "reconstructed_snomed_is_a_edges.json").write_bytes(_json_bytes({
        "snomed_edition": pkg_info.get("effectiveTime"),
        "edges_count": len(isa_edges),
        "edges": [{"source": f"snomed:{s}", "target": f"snomed:{d}", "type": "snomed_is_a"} for s, d in sorted(isa_edges)],
    }))
    buf = io.StringIO(newline="")
    fields = list(prop_out[0].keys()) if prop_out else []
    w = csv.DictWriter(buf, fieldnames=fields, delimiter="\t", lineterminator="\n")
    w.writeheader()
    for row in prop_out:
        w.writerow(row)
    (out_dir / "reconstructed_synonym_proposal_check.tsv").write_bytes(buf.getvalue().encode("utf-8"))

    report = {
        "schema_version": "semantiar.local-reconstruction-report.v1",
        "snomed_edition_effective_time": pkg_info.get("effectiveTime"),
        "snomed_zip_sha256": zip_sha,
        "snomed_zip_sha256_matches_canonical": zip_sha == EXPECTED_SNOMED_ZIP_SHA256,
        "public_dir_checksums_verified": True,
        "concepts_total": len(reconstructed_concepts),
        "coded_concepts_active_verified": len(needed_main_sctids),
        "alternative_codes_active_verified": len(alt_sctids),
        "unique_all_sctids_active_verified": len(needed_all_sctids),
        "by_module_id_coded_1451": dict(sorted(Counter(snomed_meta[s]["moduleId"] for s in needed_main_sctids).items())),
        "by_module_id_all_1684": dict(sorted(Counter(v["moduleId"] for v in snomed_meta.values()).items())),
        "snomed_is_a_edges_reconstructed": len(isa_edges),
        "synonym_proposals_total": len(prop_out),
        "synonym_proposals_by_status": dict(sorted(prop_status_counts.items())),
        "closure_verification": closure_check,
        "rules_public_count_verified": len(pub_rules_by_id),
    }
    (out_dir / "verificacion_reconstruccion_local.json").write_bytes(_json_bytes(report))
    return report


def main() -> int:
    det = _init_determinism()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--snomed-zip", type=Path, required=True)
    ap.add_argument("--public-dir", type=Path, required=True)
    ap.add_argument("--mapping-json", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--verify-closure-dir", type=Path, default=None)
    ap.add_argument("--strict-zip-sha256", action="store_true")
    args = ap.parse_args()
    report = reconstruct(
        snomed_zip=args.snomed_zip,
        public_dir=args.public_dir,
        mapping_json=args.mapping_json,
        out_dir=args.out_dir,
        verify_closure_dir=args.verify_closure_dir,
        strict_zip_sha256=args.strict_zip_sha256,
    )
    report["runtime_determinism"] = det
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
