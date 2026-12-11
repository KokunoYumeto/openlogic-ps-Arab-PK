#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Convert XDV and cover native linked glyph ink with same-action rectangles."""
import collections
import datetime
import gzip
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
sys.dont_write_bytecode = True
from fractions import Fraction as F
import fitz
import pypdf
import olp_link_pdf as base
import olp_link_xdv as xdv
import olp_link_curves as foreign
import olp_link_rectangles as rectangles
from olp_link_geometry import Geometry, page_glyphs, contains, overlaps, outward, pieces_for, rat, segments


def sha(path):
    return base.dig(Path(path).read_bytes())


def values(value):
    if isinstance(value, (tuple, list, fitz.Point, fitz.Rect)):
        return [values(x) for x in value]
    if isinstance(value, dict):
        return {key: values(x) for key, x in value.items()}
    return value








def compare_pages(before, after, additions=None):
    assert len(before) == len(after)
    rows = []
    for index, (a, b) in enumerate(zip(before, after), 1):
        pa = a.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
        pb = b.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
        assert (pa.width, pa.height, pa.n) == (pb.width, pb.height, pb.n)
        assert pa.samples == pb.samples, (index, 'RGB')
        assert a.get_text() == b.get_text(), (index, 'text')
        assert a.get_texttrace() == b.get_texttrace(), (index, 'texttrace')
        old_links, new_links = values(a.get_links()), values(b.get_links())
        count = sum(r['physical_page'] == index for r in additions) if additions is not None else 0
        assert len(new_links) == len(old_links) + count, (index, 'link count')
        assert new_links[:len(old_links)] == old_links, (index, 'original links')
        rows.append({'physical_page': index, 'every_RGB_byte_equal': True,
                     'every_text_and_texttrace_field_equal': True, 'all_original_link_records_equal': True,
                     'original_links': len(old_links), 'added_links': count,
                     'RGB_sha256': base.dig(pa.samples)})
    return rows


def write_report(path, data):
    raw = json.dumps(data, ensure_ascii=True, separators=(',', ':')).encode() + b'\n'
    Path(path).write_bytes(gzip.compress(raw, mtime=0))


def main(argv):
    assert '-o' in argv and argv.count('-o') == 1, 'Explicit xdvipdfmx -o output is required'
    out_index = argv.index('-o') + 1
    inputs = [i for i, x in enumerate(argv) if x.lower().endswith('.xdv')]
    assert len(inputs) == 1 and out_index < len(argv)
    in_index = inputs[0]
    source, output = Path(argv[in_index]), Path(argv[out_index])
    assert source.is_file() and source.resolve() != output.resolve()
    converter = shutil.which(os.environ.get('OLP_XDVIPDFMX', 'xdvipdfmx'))
    assert converter and Path(converter).resolve() != Path(__file__).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    source_bytes = source.read_bytes()
    identified, id_operations, ids = xdv.transform(source_bytes)
    marked, mark_operations, counts = xdv.mark(identified)
    report = {'license': 'CC-BY-4.0', 'utc_started': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'helper_files': {p.name: sha(p) for p in Path(__file__).parent.glob('olp_*.py')},
              'dependencies': {name: importlib.metadata.version(name) for name in ['PyMuPDF', 'pypdf', 'fonttools']},
              'source_xdv_name': source.name, 'source_xdv_sha256': base.dig(source_bytes),
              'identified_xdv_sha256': base.dig(identified), 'marked_xdv_sha256': base.dig(marked),
              'annotation_id_operations': id_operations, 'mark_operations': mark_operations,
              'both_complete_byte_inverses_verified': True, 'scope_counts': ids, 'marker_counts': counts,
              'converter_basename': Path(converter).name, 'converter_binary_sha256': sha(Path(converter).resolve()),
              'converter_options': [v for i, v in enumerate(argv) if i not in [out_index, in_index]],
              'status': 'started'}
    report_path = output.with_suffix('.olp-links.json.gz')
    with tempfile.TemporaryDirectory(prefix='.olp-links-', dir=output.parent) as temp:
        temp = Path(temp)
        marked_xdv, plain_pdf, marked_pdf, final_pdf = [temp / name for name in ['marked.xdv', 'plain.pdf', 'marked.pdf', 'final.pdf']]
        marked_xdv.write_bytes(marked)
        executions = []
        for name, xdv_input, pdf_output in [('plain', source, plain_pdf), ('marked', marked_xdv, marked_pdf)]:
            command = [converter, *argv]
            command[out_index+1] = str(pdf_output)
            command[in_index+1] = str(xdv_input)
            process = subprocess.run(command)
            executions.append({'arm': name, 'exit_code': process.returncode})
            report['converter_executions'] = executions
            assert process.returncode == 0, (name, process.returncode)
        report['plain_pdf_sha256'] = sha(plain_pdf)
        report['marked_pdf_sha256'] = sha(marked_pdf)
        with fitz.open(plain_pdf) as plain, fitz.open(marked_pdf) as observed:
            report['all_marked_page_relations'] = compare_pages(plain, observed)
        report['plan'] = rectangles.plan(marked_pdf)
        report['status'] = 'audited'
        write_report(report_path, report)
        assert report['plan']['all_glyphs_covered_and_foreign_ink_disjoint'], 'Unresolved foreign glyph ink remains; output not installed'
        report['incremental_rectangle_relation'] = rectangles.apply(marked_pdf, final_pdf, report['plan'])
        report['final_pdf_sha256'] = sha(final_pdf)
        report['utc_completed'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        report['status'] = 'pass'
        os.replace(final_pdf, output)
        write_report(report_path, report)
    print('OLP link coverage: ' + str(len(report['all_marked_page_relations'])) + ' pages, '
          + str(len(report['plan']['proposed_rectangles'])) + ' owned-ink rectangles; all page relations passed.', flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
