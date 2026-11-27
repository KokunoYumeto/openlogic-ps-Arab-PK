#!/usr/bin/env python3
"""Derive the cumulative figure inventory from the tagged editable sources."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import build_cumulative_epub as epub
import build_cumulative_reader as reader


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--through-unit", type=int, choices=(321, 372, 722), default=321)
    parser.add_argument("--pashto-source-kit", action="store_true",
                        help="Read the Pashto sources and frozen inventory of the full source kit")
    parser.add_argument(
        "--reference-map", type=Path,
        default=Path(__file__).resolve().parents[1] / "evidence" / "V070_EPUB_REFERENCE_MAP.json",
    )
    args = parser.parse_args()

    reader.EXPECTED_IDS = [f"OLP-{number:04d}" for number in range(1, args.through_unit + 1)]
    epub.THROUGH_UNIT = args.through_unit
    epub.CHAPTER_COUNT, expected_references, expected_segments, expected_figures = {
        321: (31, 785, 3414, 31),
        372: (37, 939, 3852, 31),
        722: (78, None, 7156, None),
    }[args.through_unit]
    epub.REFERENCE_MAP_PATH = args.reference_map.resolve()
    reference_record, references = epub.load_reference_map()
    if reference_record["status"] != "accepted_pdf_numbering_replayed":
        raise ValueError("reference map must be replayed from the reader")
    if expected_references is not None and len(references) != expected_references:
        raise ValueError("reference map does not match the accepted reader scope")
    if args.through_unit == 722:
        expected_figures = epub.full_reader_figure_count(references)

    units, _provenance = epub.load_units(pashto_source_kit=args.pashto_source_kit)
    targets = epub.build_reference_targets(units, references)
    state = epub.TransformState(
        tokens=epub.TokenRegistry(),
        reference_map=references,
        reference_targets=targets,
    )
    for unit in units:
        epub.transform_unit(unit, state)
    if (state.stats["segment_start_anchors"], state.stats["segment_end_anchors"], len(state.figures)) != (expected_segments, expected_segments, expected_figures):
        raise ValueError("segment or figure inventory differs from the accepted scope")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(state.figures, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"units": len(units), "segments": expected_segments, "figures": expected_figures, "output": str(args.output.resolve())}))


if __name__ == "__main__":
    main()
