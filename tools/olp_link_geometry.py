#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import collections, copy
from fractions import Fraction as F
import fitz, pypdf
from pypdf.generic import ContentStream
import olp_link_pdf as base
import olp_link_curves as quad
import olp_link_curves as joins
import olp_link_curves as foreign

def rat(values):
    return [[x.numerator, x.denominator] for x in values]


def rect(points):
    return [min(x[0] for x in points), min(x[1] for x in points),
            max(x[0] for x in points), max(x[1] for x in points)]


def contains(a, b):
    return a[0] <= b[0] and a[1] <= b[1] and a[2] >= b[2] and a[3] >= b[3]


def overlaps(a, b):
    return max(a[0], b[0]) <= min(a[2], b[2]) and max(a[1], b[1]) <= min(a[3], b[3])


def corners(box):
    return [(box[0], box[1]), (box[0], box[3]), (box[2], box[1]), (box[2], box[3])]


def half(points):
    rows = [list(points)]
    while len(rows[-1]) > 1:
        rows.append([tuple((a+b)/2 for a, b in zip(x, y)) for x, y in zip(rows[-1], rows[-1][1:])])
    return tuple(row[0] for row in rows), tuple(row[-1] for row in reversed(rows))


def segments(outline):
    result = []
    current = start = None
    for ci, (command, args) in enumerate(outline['exact_outline_commands']):
        points = [tuple(F(*x) for x in q) if q is not None else None for q in args]
        if command == 'moveTo':
            assert current is None and len(points) == 1
            current = start = points[0]
        elif command == 'lineTo':
            assert current is not None
            for si, end in enumerate(points):
                result.append((ci, si, (current, end)))
                current = end
        elif command == 'qCurveTo':
            if points[-1] is None:
                assert current is None
                current = start = tuple((a+b)/2 for a, b in zip(points[-2], points[0]))
                points[-1] = current
            assert current is not None and len(points) >= 2
            for si, control in enumerate(points[:-1]):
                end = points[-1] if si == len(points)-2 else tuple((a+b)/2 for a, b in zip(control, points[si+1]))
                result.append((ci, si, (current, control, end)))
                current = end
        elif command == 'curveTo':
            assert current is not None and len(points) == 3
            result.append((ci, 0, (current, *points)))
            current = points[-1]
        elif command in ['closePath', 'endPath']:
            assert current is not None and not points
            if command == 'closePath':
                result.append((ci, 0, (current, start)))
            current = start = None
        else:
            raise AssertionError(command)
    assert current is None
    return result


def tight_bounds(curves):
    bounds = []
    for ci, si, points in curves:
        if len(points) <= 3:
            bounds.append(rect([quad.evaluate(points, t) for t in quad.parameters(points)]))
            continue
        queue = [(points, 0)]
        while queue:
            part, depth = queue.pop()
            hull = rect(part)
            ends = rect([part[0], part[-1]])
            if max(abs(x-y) for x, y in zip(hull, ends)) <= F(1, 4096):
                bounds.append(hull)
            else:
                assert depth < 32
                a, b = half(part)
                queue.extend([(a, depth+1), (b, depth+1)])
    return rect([q for b in bounds for q in corners(b)]) if bounds else None


def outward(box):
    lo = lambda x: F((x*1000).__floor__(), 1000)
    hi = lambda x: F((x*1000).__ceil__(), 1000)
    return [lo(box[0]), lo(box[1]), hi(box[2]), hi(box[3])]


def pieces_for(box, old):
    candidates = [('left', [box[0], box[1], min(old[0], box[2]), box[3]]),
                  ('right', [max(old[2], box[0]), box[1], box[2], box[3]]),
                  ('bottom', [max(old[0], box[0]), box[1], min(old[2], box[2]), min(old[1], box[3])]),
                  ('top', [max(old[0], box[0]), max(old[3], box[1]), min(old[2], box[2]), box[3]])]
    result = [(side, b) for side, b in candidates if b[0] < b[2] and b[1] < b[3]]
    xs = sorted({box[0], box[2], max(box[0], min(box[2], old[0])), max(box[0], min(box[2], old[2]))})
    ys = sorted({box[1], box[3], max(box[1], min(box[3], old[1])), max(box[1], min(box[3], old[3]))})
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            cell = [x0, y0, x1, y1]
            assert contains(old, cell) or any(contains(b, cell) for _, b in result)
    return result


class Geometry:
    def __init__(self, reader, document):
        self.reader, self.document = reader, document
        self.fonts = {}
        self.linear_cache = {}

    def font(self, xref):
        if xref not in self.fonts:
            self.fonts[xref] = base.Font(xref, self.reader, self.document)
        return self.fonts[xref]

    def bounds(self, font, code, transform_user, state):
        linear = transform_user[:4] + (F(0), F(0))
        key = (font.xref, code, linear, state['render'], state['width'], state['join'], state['cap'], state['miter'])
        if key not in self.linear_cache:
            points, outline = font.outline(code)
            curves = [(ci, si, tuple(base.point(q, linear) for q in pts)) for ci, si, pts in segments(outline)]
            bound = tight_bounds(curves)
            stroke_record = None
            if bound and state['render'] in [1, 2, 5, 6]:
                assert state['join'] == 0 and state['miter'] == 10
                halfwidth = state['width'] / 2
                bound = [bound[0]-halfwidth, bound[1]-halfwidth, bound[2]+halfwidth, bound[3]+halfwidth]
                stroke_record = joins.join_domain(outline, linear, state['width'])
                assert not stroke_record['unhandled_exact_cases'], (font.name, code, stroke_record['unhandled_exact_cases'])
                points = corners(bound)
                for item in stroke_record['joins']:
                    x, y = [F(*q) for q in item['user_vertex']]
                    radius = F(*item['user_radius_upper'])
                    points += corners([x-radius, y-radius, x+radius, y+radius])
                bound = rect(points)
            self.linear_cache[key] = (bound, outline, stroke_record)
        bound, outline, stroke_record = self.linear_cache[key]
        if bound is None:
            return None, outline, stroke_record
        translated = [(x+transform_user[4], y+transform_user[5]) for x, y in corners(bound)]
        return rect([base.point(q, state['ctm']) for q in translated]), outline, stroke_record


def page_glyphs(reader, document, physical, geometry):
    page = reader.pages[physical-1]
    raw = page.get_contents().get_data()
    operations = list(base.Lexer(raw).operations())
    independent = ContentStream(page.get_contents(), reader).operations
    assert len(operations) == len(independent)
    for (operands, token), (values, op) in zip(operations, independent):
        assert token['value'] == op.decode() and [base.comparable(x) for x in operands] == [base.pypdf_value(x) for x in values]
    resources = page['/Resources']
    fonts = {str(k): geometry.font(v.idnum) for k, v in resources['/Font'].items()}
    state = {'ctm': base.IDENTITY, 'font': None, 'size': F(0), 'charspace': F(0), 'wordspace': F(0),
             'horizontal': F(1), 'rise': F(0), 'render': 0, 'width': F(1), 'join': 0, 'cap': 0, 'miter': F(10)}
    stack, marked, glyphs = [], [], []
    tm = tlm = base.IDENTITY
    inside = False
    for operands, token in operations:
        op = token['value']
        values = [base.comparable(x) for x in operands]
        if op == 'q':
            stack.append(copy.copy(state))
        elif op == 'Q':
            state = stack.pop()
        elif op == 'cm':
            state['ctm'] = base.multiply(tuple(values), state['ctm'])
        elif op == 'BT':
            assert not inside
            inside = True
            tm = tlm = base.IDENTITY
        elif op == 'ET':
            assert inside
            inside = False
        elif op == 'BDC':
            assert len(values) == 2
            if values[0] == '/OLPLink':
                assert set(values[1]) == {'/ID'}
                marked.append(('link', int(values[1]['/ID'])))
            else:
                assert values[0] == '/Span' and set(values[1]) == {'/ActualText'}
                marked.append(('ActualText', None))
        elif op == 'EMC':
            assert marked
            marked.pop()
        elif op == 'Tf':
            state['font'], state['size'] = fonts[values[0]], values[1]
        elif op == 'Td':
            assert inside
            tlm = base.multiply((F(1), F(0), F(0), F(1), values[0], values[1]), tlm)
            tm = tlm
        elif op in ['Tr', 'w', 'j', 'J', 'M', 'Tc', 'Tw', 'Tz', 'Ts']:
            key = {'Tr': 'render', 'w': 'width', 'j': 'join', 'J': 'cap', 'M': 'miter', 'Tc': 'charspace', 'Tw': 'wordspace', 'Tz': 'horizontal', 'Ts': 'rise'}[op]
            state[key] = values[0]/100 if op == 'Tz' else values[0]
        elif op == 'TJ':
            assert inside and len(operands) == 1 and operands[0]['type'] == 'array'
            font = state['font']
            scope = [sid for kind, sid in marked if kind == 'link']
            assert len(scope) <= 1
            for item in operands[0]['value']:
                if item['type'] == 'number':
                    dx = -item['value'] * state['size'] * state['horizontal'] / 1000
                    tm = base.multiply((F(1), F(0), F(0), F(1), dx, F(0)), tm)
                    continue
                assert item['type'] == 'string'
                data = item['value']
                step = 2 if font.kind == '/Type0' else 1
                assert len(data) % step == 0
                for offset in range(0, len(data), step):
                    code = int.from_bytes(data[offset:offset+step], 'big')
                    scale = (state['size']*state['horizontal']/font.units, F(0), F(0), state['size']/font.units, F(0), state['rise'])
                    user = base.multiply(scale, tm)
                    transform = base.multiply(user, state['ctm'])
                    assert state['render'] in [0, 1, 2, 3]
                    bounds, outline, stroke = geometry.bounds(font, code, user, state) if state['render'] != 3 else (None, None, None)
                    glyphs.append({'ordinal': len(glyphs), 'scope': scope[0] if scope else None,
                                   'font': font, 'code': code, 'bounds': bounds, 'outline': outline,
                                   'matrix': transform, 'render': state['render'], 'width': state['width'],
                                   'stroke': stroke, 'operator_interval': token['interval']})
                    width = font.widths.get(code, font.default_width)
                    assert width is not None
                    dx = (F(width, 1000)*state['size'] + state['charspace'] + (state['wordspace'] if step == 1 and code == 32 else 0)) * state['horizontal']
                    tm = base.multiply((F(1), F(0), F(0), F(1), dx, F(0)), tm)
        elif op == 'Do':
            ob = resources['/XObject'][values[0]].get_object()
            if ob['/Subtype'] == '/Form':
                assert not any(operator in [b'BT', b'Tf', b'Tj', b'TJ', b'Do'] for values, operator in ContentStream(ob, reader).operations)
            else:
                assert ob['/Subtype'] == '/Image'
        elif op == 'gs':
            ext = resources['/ExtGState'][values[0]].get_object()
            assert not set(ext).intersection(['/Font', '/LW', '/LC', '/LJ', '/ML', '/TR', '/TR2'])
        else:
            assert op in ['G', 'g', 'RG', 'rg', 'K', 'k', 'm', 'l', 'c', 'v', 'y', 'h', 're', 'S', 's', 'f', 'f*', 'F', 'B', 'B*', 'b', 'b*', 'n', 'W', 'W*', 'd'], (physical, op)
    assert not inside and not stack and not marked
    return glyphs, {'physical_page': physical, 'content_sha256': base.dig(raw), 'operators': len(operations),
                    'every_literal_operand_matches_independent_decoder': True, 'glyphs': len(glyphs)}

