#!/usr/bin/env python3
"""Prepare guarded XeLaTeX inputs and deterministically render EPUB SVG figures."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_FIGURES = 20
SVG_NS = "http://www.w3.org/2000/svg"
SPHERE_STYLE = Path("upstream/sty/ptolemaicastronomy.sty")
SPHERE_MACROS = re.compile(
    r"\\(?:sphere(?:plot|system|layer|fill|intersect|pos)|proposition(?:plot|intersect)?)(?![A-Za-z])"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def semantic_inventory_sha256(figures: list[dict]) -> str:
    payload = json.dumps(
        figures,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def load_inventory(path: Path) -> list[dict]:
    figures = json.loads(path.read_text(encoding="utf-8"))
    if len(figures) != EXPECTED_FIGURES:
        raise ValueError(
            f"expected {EXPECTED_FIGURES} figures, found {len(figures)}"
        )
    expected_ids = [
        f"figure-{number:03d}"
        for number in range(1, EXPECTED_FIGURES + 1)
    ]
    if [figure["id"] for figure in figures] != expected_ids:
        raise ValueError("figure IDs are not complete and ordered")
    for figure in figures:
        if figure["source_kind"] not in {"olasset", "inline_tikz"}:
            raise ValueError(f"unknown figure source kind: {figure}")
        if not figure["tex_body"].strip():
            raise ValueError(f"empty TeX body for {figure['id']}")
    return figures


def document(body: str) -> str:
    # A source figure contains two diagrams stacked inside center. The
    # standalone class typesets its body in LR mode, where center/paragraph
    # breaks are invalid. Pack the two original diagrams vertically in one
    # TeX box so the SVG preserves their order and needs only one PDF page.
    if body.count(r"\begin{tikzpicture}") == 2:
        pattern = (
            r"\s*\\begin\{center\}\s*"
            r"(\\begin\{tikzpicture\}.*?\\end\{tikzpicture\})"
            r"(?:\\\\\s*|\s+)"
            r"(\\begin\{tikzpicture\}.*?\\end\{tikzpicture\})"
            r"\s*\\end\{center\}\s*"
        )
        match = re.fullmatch(pattern, body, re.DOTALL)
        if not match:
            raise ValueError("unexpected two-diagram figure structure")
        body = (
            r"\vbox{\hbox{" + match.group(1) + r"}"
            r"\kern1em\hbox{" + match.group(2) + r"}}"
        )
    upstream = (ROOT / "upstream").as_posix()
    extra_tikz = ",intersections" if re.search(r"name (?:path|intersections)", body) else ""
    sphere_style = (
        rf"\input{{{(ROOT / SPHERE_STYLE).as_posix()}}}" + "\n"
        if SPHERE_MACROS.search(body) else ""
    )
    return rf"""\documentclass[border=3pt]{{standalone}}
\usepackage{{fontspec}}
\setmainfont[Script=Arabic]{{Amiri}}
\newfontfamily\latinfont{{Latin Modern Roman}}
\usepackage{{amsmath,amssymb,amsfonts,mathrsfs,mathtools,nicefrac,stmaryrd}}
\usepackage{{xparse,etoolbox,xpunctuate,mfirstuc}}
\usepackage{{graphicx,tikz,xcolor}}
\usetikzlibrary{{arrows,automata,positioning,calc,decorations.pathmorphing{extra_tikz}}}
\usepackage{{bidi}}
\newcommand*{{\DeclareDocumentMacro}}[2]{{\def#1{{#2}}}}
\NewDocumentCommand{{\settexttoken}}{{m s m m o o}}{{}}
\makeatletter
\input{{{upstream}/sty/open-logic-formulas.sty}}
\input{{{upstream}/sty/open-logic-selective.sty}}
\input{{{upstream}/open-logic-config.sty}}
{sphere_style}\makeatother
\begin{{document}}
\begin{{LTR}}
{body}
\end{{LTR}}
\end{{document}}
"""


def prepare(inventory_path: Path, build_dir: Path) -> None:
    figures = load_inventory(inventory_path)
    build_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    for figure in figures:
        base = figure["id"]
        body = figure["tex_body"]
        asset_name = figure["source_path"]
        source_path = None
        if asset_name is not None:
            source_path = (ROOT / asset_name).resolve()
            source_path.relative_to(ROOT)
            if body != rf"\input{{{asset_name}}}":
                raise ValueError(f"unexpected external figure body: {base}")
            body = rf"\input{{{source_path.as_posix()}}}"
        tex_path = build_dir / f"{base}.tex"
        tex_path.write_text(
            document(body),
            encoding="utf-8",
            newline="\n",
        )
        record = {
            "id": base,
            "unit_id": figure["unit_id"],
            "source_kind": figure["source_kind"],
            "source_path": figure["source_path"],
            "tex": {
                "path": str(tex_path),
                "bytes": tex_path.stat().st_size,
                "sha256": sha256(tex_path),
            },
        }
        if SPHERE_MACROS.search(figure["tex_body"]):
            style_path = ROOT / SPHERE_STYLE
            record["source_style"] = {
                "path": SPHERE_STYLE.as_posix(),
                "bytes": style_path.stat().st_size,
                "sha256": sha256(style_path),
            }
        if source_path is not None:
            record["source_asset"] = {
                "path": source_path.relative_to(ROOT).as_posix(),
                "bytes": source_path.stat().st_size,
                "sha256": sha256(source_path),
            }
        records.append(record)
    record_path = build_dir / "figure-inputs.json"
    record_path.write_text(
        json.dumps(
            {
                "schema": "openlogic-ps-Arab-PK-cumulative-epub-figure-inputs/1",
                "status": "prepared_for_guarded_tex",
                "inventory": {
                    "path": str(inventory_path.resolve()),
                    "bytes": inventory_path.stat().st_size,
                    "sha256": sha256(inventory_path),
                },
                "figure_count": len(records),
                "document_bases": [record["id"] for record in records],
                "figures": records,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "status": "prepared_for_guarded_tex",
                "figure_count": len(records),
                "build_dir": str(build_dir),
                "input_record": str(record_path),
            }
        )
    )


def convert(
    inventory_path: Path, build_dir: Path, output_dir: Path, guard_receipts: list[Path] | None = None
) -> None:
    figures = load_inventory(inventory_path)
    inputs_path = build_dir / "figure-inputs.json"
    inputs = json.loads(inputs_path.read_text(encoding="utf-8"))
    if (
        inputs.get("schema")
        != "openlogic-ps-Arab-PK-cumulative-epub-figure-inputs/1"
        or inputs.get("status") != "prepared_for_guarded_tex"
        or inputs.get("inventory", {}).get("sha256")
        != sha256(inventory_path)
        or inputs.get("figure_count") != len(figures)
    ):
        raise ValueError("prepared figure inputs differ from the inventory")
    receipt_paths = guard_receipts or [build_dir / "TEX_RECEIPT.json"]
    bases = [figure["id"] for figure in figures]
    input_hashes = {entry["id"]: entry["tex"]["sha256"] for entry in inputs["figures"]}
    for entry in inputs["figures"]:
        style = entry.get("source_style")
        if style is not None and (
            style["path"] != SPHERE_STYLE.as_posix()
            or style["sha256"] != sha256(ROOT / SPHERE_STYLE)
        ):
            raise ValueError(f"{entry['id']}: source style differs from its prepared input")
    passes_by_input: dict[tuple[str, str], dict] = {}
    passes_by_job: dict[tuple[str, str], dict] = {}
    for path in receipt_paths:
        receipt = json.loads(path.read_text(encoding="utf-8-sig"))
        if not receipt.get("acquired") or receipt.get("status") not in {"processes-completed", "failed"}:
            raise ValueError(f"{path}: guarded TeX receipt did not acquire the slot")
        receipt_hash = sha256(path)
        runs = receipt.get("passes", [])
        variant = "figures" if any(item.get("build") == "figures" for item in runs) else "primary"
        for item in runs:
            if item.get("build") != variant or item.get("exit_code") != 0:
                continue
            base = item["document"]
            pdf_hash = item.get("pdf_sha256")
            tex_hash = item.get("tex_sha256")
            if (
                not re.fullmatch(r"figure-\d{3}", base)
                or item.get("pass") != 1
                or item.get("captured_job_active_processes_after") != 0
                or not pdf_hash
            ):
                raise ValueError(f"{path}: invalid guarded figure pass {base}")
            provenance = {"document": base, "receipt_sha256": receipt_hash}
            if tex_hash:
                passes_by_input.setdefault((tex_hash, pdf_hash), provenance)
            else:
                passes_by_job[(base, pdf_hash)] = provenance
    matched_passes = {}
    for base in bases:
        expected_input = input_hashes[base]
        pdf_hash = sha256(build_dir / f"{base}.pdf")
        # Inserting a figure can change later job names. Reuse a PDF under a
        # different name only when its guarded TeX input and PDF hashes match.
        provenance = passes_by_input.get((expected_input, pdf_hash))
        if provenance is None:
            provenance = passes_by_job.get((base, pdf_hash))
        if provenance is None or sha256(build_dir / f"{base}.tex") != expected_input:
            raise ValueError(f"{base}: figure input or PDF differs from its completed guarded pass")
        matched_passes[base] = provenance

    pdftocairo = shutil.which("pdftocairo")
    if not pdftocairo:
        raise FileNotFoundError("pdftocairo is required")
    if output_dir.exists():
        shutil.rmtree(output_dir)
    replay_dir = output_dir.with_name(output_dir.name + "-replay")
    if replay_dir.exists():
        shutil.rmtree(replay_dir)
    output_dir.mkdir(parents=True)
    replay_dir.mkdir(parents=True)
    environment = {
        **os.environ,
        "SOURCE_DATE_EPOCH": "1788480000",
        "FORCE_SOURCE_DATE": "1",
    }

    records: list[dict] = []
    for figure in figures:
        base = figure["id"]
        pdf = build_dir / f"{base}.pdf"
        if not pdf.is_file():
            raise FileNotFoundError(pdf)
        outputs = [
            output_dir / f"{base}.svg",
            replay_dir / f"{base}.svg",
        ]
        diagnostics: list[str] = []
        for output in outputs:
            command = [
                pdftocairo,
                "-svg",
                str(pdf),
                str(output),
            ]
            result = subprocess.run(
                command,
                cwd=build_dir,
                env=environment,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="strict",
                check=False,
            )
            diagnostics.append(result.stdout + result.stderr)
            if result.returncode:
                raise RuntimeError(
                    f"pdftocairo failed for {base}: {diagnostics[-1]}"
                )
        if outputs[0].read_bytes() != outputs[1].read_bytes():
            raise ValueError(f"non-deterministic SVG replay for {base}")
        root = ET.fromstring(outputs[0].read_bytes())
        if root.tag != f"{{{SVG_NS}}}svg":
            raise ValueError(f"invalid SVG root for {base}")
        if not root.attrib.get("viewBox"):
            raise ValueError(f"SVG lacks viewBox for {base}")
        for element in root.iter():
            for value in element.attrib.values():
                if "file:" in value or str(ROOT) in value:
                    raise ValueError(f"SVG leaks a local path for {base}")
        records.append(
            {
                "id": base,
                "unit_id": figure["unit_id"],
                "source_kind": figure["source_kind"],
                "guarded_tex": matched_passes[base],
                "pdf": {
                    "bytes": pdf.stat().st_size,
                    "sha256": sha256(pdf),
                },
                "svg": {
                    "path": str(outputs[0]),
                    "bytes": outputs[0].stat().st_size,
                    "sha256": sha256(outputs[0]),
                    "viewBox": root.attrib["viewBox"],
                },
                "deterministic_replay": True,
                "converter_diagnostics": diagnostics[0].strip().splitlines(),
            }
        )
    asset_paths = [Path(figure["source_path"]) for figure in figures if figure["source_path"]]
    if any(path.is_absolute() for path in asset_paths) and any(
        not path.is_absolute() for path in asset_paths
    ):
        raise ValueError("figure inventory mixes checkout and repository-relative assets")
    inventory_scope = (
        {"semantic_path_scope": "repository-relative"}
        if asset_paths and not asset_paths[0].is_absolute()
        else {}
    )
    record_path = output_dir / "figure-render.json"
    record_path.write_text(
        json.dumps(
            {
                "schema": "openlogic-ps-Arab-PK-cumulative-epub-figure-render/1",
                "status": "accepted",
                "figure_count": len(records),
                "inventory": {
                    "path": str(inventory_path),
                    "bytes": inventory_path.stat().st_size,
                    "sha256": sha256(inventory_path),
                    "semantic_sha256": semantic_inventory_sha256(figures),
                    **inventory_scope,
                },
                "figure_inputs": {
                    "path": str(inputs_path),
                    "sha256": sha256(inputs_path),
                },
                "guarded_tex_receipts": [
                    {"path": str(path), "sha256": sha256(path)} for path in receipt_paths
                ],
                "pdftocairo": (
                    lambda result: (result.stdout + result.stderr)
                    .strip()
                    .splitlines()[0]
                )(
                    subprocess.run(
                    [pdftocairo, "-v"],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    check=True,
                    )
                ),
                "figures": records,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "status": "accepted",
                "figure_count": len(records),
                "output_dir": str(output_dir),
                "render_record": str(record_path),
            }
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected-figures", type=int, choices=(20, 31, 68, 69), default=20)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--build-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--guard-receipt", type=Path, action="append",
                        help="Guard receipt for a combined or resumed figure build; repeat to combine receipts")
    parser.add_argument(
        "--phase", choices=("prepare", "convert"), required=True
    )
    args = parser.parse_args()
    global EXPECTED_FIGURES
    EXPECTED_FIGURES = args.expected_figures
    if args.phase == "prepare":
        prepare(args.inventory.resolve(), args.build_dir.resolve())
    else:
        if args.output_dir is None:
            parser.error("--output-dir is required for --phase convert")
        convert(
            args.inventory.resolve(),
            args.build_dir.resolve(),
            args.output_dir.resolve(),
            [path.resolve() for path in args.guard_receipt] if args.guard_receipt else None,
        )


if __name__ == "__main__":
    main()
