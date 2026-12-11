#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import hashlib, io, json, re
from fractions import Fraction as F
import fitz, pypdf
from pypdf.generic import NumberObject
from fontTools import agl
from fontTools.cffLib import CFFFontSet
from fontTools.encodings.StandardEncoding import StandardEncoding
from fontTools.misc.psCharStrings import T2OutlineExtractor, SimpleT2Decompiler
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
IDENTITY = (F(1), F(0), F(0), F(1), F(0), F(0))

def dig(raw):
    return hashlib.sha256(raw).hexdigest()


def enc(value):
    return (json.dumps(value, ensure_ascii=True, separators=(',', ':')) + '\n').encode()


def rational(value):
    return [value.numerator, value.denominator]


def matrix(value):
    return [rational(x) for x in value]


def multiply(a, b):
    """Six exact coefficients of applying affine a followed by affine b."""
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3],
            a[4]*b[0]+a[5]*b[2]+b[4], a[4]*b[1]+a[5]*b[3]+b[5])


def point(p, m):
    return (p[0]*m[0]+p[1]*m[2]+m[4], p[0]*m[1]+p[1]*m[3]+m[5])


def inverse(m):
    det = m[0]*m[3]-m[1]*m[2]; assert det
    result = (m[3]/det, -m[1]/det, -m[2]/det, m[0]/det,
              (m[2]*m[5]-m[3]*m[4])/det, (m[1]*m[4]-m[0]*m[5])/det)
    assert multiply(m, result) == IDENTITY and multiply(result, m) == IDENTITY
    return result


class Lexer:
    """A byte-interval-preserving parser for the observed finite content syntax."""
    spaces = b'\x00\x09\x0a\x0c\x0d\x20'
    delimiters = b'()<>[]{}/%'

    def __init__(self, raw):
        self.raw = raw; self.pos = 0

    def skip(self):
        while self.pos < len(self.raw):
            if self.raw[self.pos] in self.spaces:
                self.pos += 1
            elif self.raw[self.pos] == 37:
                while self.pos < len(self.raw) and self.raw[self.pos] not in b'\r\n': self.pos += 1
            else:
                break

    def token(self):
        self.skip(); start = self.pos; raw = self.raw; assert start < len(raw)
        c = raw[start]; self.pos += 1
        if c == 91:
            items = []
            while True:
                self.skip(); assert self.pos < len(raw)
                if raw[self.pos] == 93: self.pos += 1; break
                items.append(self.token())
            return {'type': 'array', 'value': items, 'interval': [start, self.pos]}
        if c == 40:
            data = bytearray(); depth = 1
            while depth:
                assert self.pos < len(raw)
                c = raw[self.pos]; self.pos += 1
                if c == 92:
                    c = raw[self.pos]; self.pos += 1
                    if c in b'nrtbf': data.append(dict(zip(b'nrtbf', b'\n\r\t\b\f'))[c])
                    elif c in b'01234567':
                        digits = bytes([c])
                        while len(digits) < 3 and self.pos < len(raw) and raw[self.pos] in b'01234567':
                            digits += raw[self.pos:self.pos+1]; self.pos += 1
                        data.append(int(digits, 8) & 255)
                    elif c in b'\r\n':
                        if c == 13 and self.pos < len(raw) and raw[self.pos] == 10: self.pos += 1
                    else: data.append(c)
                elif c == 40: depth += 1; data.append(c)
                elif c == 41:
                    depth -= 1
                    if depth: data.append(c)
                elif c == 13:
                    if self.pos < len(raw) and raw[self.pos] == 10: self.pos += 1
                    data.append(10)
                else: data.append(c)
            return {'type': 'string', 'value': bytes(data), 'interval': [start, self.pos]}
        if c == 60:
            if raw[self.pos] == 60:
                self.pos += 1; items = []
                while True:
                    self.skip()
                    if raw[self.pos:self.pos+2] == b'>>': self.pos += 2; break
                    key = self.token(); assert key['type'] == 'name'
                    value = self.token(); items.append((key, value))
                assert len({k['value'] for k,v in items}) == len(items)
                return {'type':'dictionary','value':items,'interval':[start,self.pos]}
            end = raw.index(b'>', self.pos); data = bytes(x for x in raw[self.pos:end] if x not in self.spaces)
            assert re.fullmatch(rb'[0-9a-fA-F]*', data)
            self.pos = end + 1
            return {'type': 'string', 'value': bytes.fromhex((data + (b'0' if len(data) % 2 else b'')).decode()), 'interval': [start, self.pos]}
        if c == 47:
            while self.pos < len(raw) and raw[self.pos] not in self.spaces + self.delimiters: self.pos += 1
            name = re.sub(rb'#([0-9A-Fa-f]{2})', lambda m: bytes([int(m[1], 16)]), raw[start+1:self.pos])
            return {'type': 'name', 'value': '/' + name.decode('latin1'), 'interval': [start, self.pos]}
        while self.pos < len(raw) and raw[self.pos] not in self.spaces + self.delimiters: self.pos += 1
        word = raw[start:self.pos]
        assert word and self.pos > start
        number = re.fullmatch(rb'[+-]?(?:\d+(?:\.\d*)?|\.\d+)', word)
        return {'type': 'number' if number else 'operator',
                'value': F(word.decode()) if number else word.decode('ascii'), 'interval': [start, self.pos]}

    def operations(self):
        operands = []
        while True:
            self.skip()
            if self.pos == len(self.raw): break
            token = self.token()
            if token['type'] == 'operator':
                yield operands, token
                operands = []
            else: operands.append(token)
        assert not operands


class ExactCFFExtractor(T2OutlineExtractor):
    """Execute the bound Type2 token program with rational stack arithmetic."""
    def execute(self, char_string):
        bytecode = char_string.bytecode
        program = char_string.program
        self.subrLevel += 1
        try:
            SimpleT2Decompiler.execute(self, char_string,
                pushToStack=lambda x: self.operandStack.append(F(x) if isinstance(x, (int, float)) else x))
        finally:
            char_string.bytecode = bytecode; char_string.program = program
            self.subrLevel -= 1
        if self.subrLevel == 0: self.endPath()

    def op_callsubr(self, index):
        value = self.pop(); assert value.denominator == 1
        self.execute(self.localSubrs[int(value) + self.localBias])

    def op_callgsubr(self, index):
        value = self.pop(); assert value.denominator == 1
        self.execute(self.globalSubrs[int(value) + self.globalBias])

    def op_endchar(self, index):
        self.endPath(); args = self.popallWidth()
        if args:
            adx, ady, base, accent = args; assert base.denominator == accent.denominator == 1
            self.pen.addComponent(StandardEncoding[int(base)], IDENTITY)
            self.pen.addComponent(StandardEncoding[int(accent)], (1, 0, 0, 1, adx, ady))

    def op_blend(self, index):
        raise AssertionError('CFF blend is outside this finite static-font certificate.')


class Font:
    def __init__(self, xref, reader, document):
        self.xref = xref; self.object = reader.get_object(xref); self.kind = str(self.object['/Subtype'])
        name, extension, unused, raw = document.extract_font(xref)
        self.raw = raw; self.extension = extension; self.points = {}; self.widths = {}
        self.meta = {'xref': xref, 'font_object_canonical_sha256': dig(document.xref_object(xref).encode()),
                     'embedded_program_sha256': dig(raw), 'embedded_program_bytes': len(raw),
                     'extracted_extension': extension, 'PDF_subtype': self.kind}
        if extension == 'ttf':
            self.tt = TTFont(io.BytesIO(raw)); assert 'fvar' not in self.tt
            self.glyphset = self.tt.getGlyphSet(); self.glyph_order = self.tt.getGlyphOrder()
            self.name = self.tt['name'].getDebugName(6)
            self.units = self.tt['head'].unitsPerEm
        else:
            assert extension in ['cff', 'cid']
            self.cff = CFFFontSet(); self.cff.decompile(io.BytesIO(raw), None); assert len(self.cff.fontNames) == 1
            self.top = self.cff[self.cff.fontNames[0]]; assert 'FontMatrix' not in self.top.rawDict
            assert all('FontMatrix' not in fd.rawDict for fd in getattr(self.top, 'FDArray', []))
            self.name = self.cff.fontNames[0]; self.units = 1000
            self.glyph_order = self.top.charset
        self.name = re.sub(r'^[A-Z]{6}\+', '', self.name)
        self.meta.update(postscript_name=self.name, units_per_em=self.units,
                         font_space_matrix=[[1, self.units], [0, 1], [0, 1], [1, self.units], [0, 1], [0, 1]])
        if self.kind == '/Type0':
            assert self.object['/Encoding'] == '/Identity-H'
            child = self.object['/DescendantFonts'][0].get_object(); self.default_width = int(child.get('/DW', 1000))
            assert isinstance(child.get('/DW', NumberObject(1000)), NumberObject)
            values = child.get('/W', []); values = values.get_object() if hasattr(values, 'get_object') else values; i = 0
            while i < len(values):
                start = values[i]; assert isinstance(start, NumberObject); i += 1
                data = values[i]; i += 1
                if isinstance(data, list):
                    for offset, width in enumerate(data):
                        assert isinstance(width, NumberObject); self.widths[int(start)+offset] = int(width)
                else:
                    end = data; width = values[i]; i += 1
                    assert isinstance(end, NumberObject) and isinstance(width, NumberObject)
                    for code in range(int(start), int(end)+1): self.widths[code] = int(width)
            if extension == 'ttf':
                assert child['/CIDToGIDMap'] == '/Identity'
                self.mapping = {i: (i, name) for i, name in enumerate(self.glyph_order)}
            else:
                assert 'ROS' in self.top.rawDict
                self.mapping = {int(name[3:]): (i, name) for i, name in enumerate(self.glyph_order) if name.startswith('cid')}
                self.mapping[0] = (0, '.notdef')
        else:
            assert self.kind == '/Type1' and extension == 'cff'
            encoding = self.object.get('/Encoding')
            if encoding is None:
                names = self.top.Encoding
                if isinstance(names, str): assert names == 'StandardEncoding'; names = StandardEncoding
                names = list(names)
            else:
                assert encoding.get('/BaseEncoding') == '/WinAnsiEncoding'
                names = ['.notdef'] * 256
                for code in range(256):
                    try: uni = ord(bytes([code]).decode('cp1252'))
                    except UnicodeDecodeError: continue
                    names[code] = agl.UV2AGL.get(uni, '.notdef')
                names[160] = 'space'; names[173] = 'hyphen'
                for code in [127, 129, 141, 143, 144, 157]: names[code] = 'bullet'
                index = None
                for value in encoding.get('/Differences', []):
                    if isinstance(value, NumberObject): index = int(value)
                    else: assert index is not None; names[index] = str(value)[1:]; index += 1
            positions = {name: i for i, name in enumerate(self.glyph_order)}
            self.mapping = {code: (positions[name], name) for code, name in enumerate(names) if name in positions}
            first = int(self.object['/FirstChar']); values = self.object['/Widths']
            assert all(isinstance(x, NumberObject) for x in values)
            self.widths = {first+i: int(width) for i, width in enumerate(values)}; self.default_width = None
        self.meta['literal_integer_widths'] = self.widths
        self.meta['default_width'] = self.default_width

    def signature(self, code):
        gid, glyph = self.mapping[code]
        return ['native', self.name, code] if self.kind == '/Type0' else ['traditional', self.name, glyph]

    def outline(self, code):
        if code in self.points: return self.points[code]
        gid, name = self.mapping[code]
        operations = []; active = set()

        def draw(glyph, transform):
            assert glyph not in active; active.add(glyph); pen = RecordingPen()
            if self.extension == 'ttf':
                self.glyphset[glyph].draw(pen)
            else:
                char = self.top.CharStrings[glyph]
                private = char.private
                extractor = ExactCFFExtractor(pen, getattr(private, 'Subrs', []), char.globalSubrs,
                    private.nominalWidthX, private.defaultWidthX, private, None)
                extractor.execute(char)
            for command, arguments in pen.value:
                if command == 'addComponent':
                    child, affine = arguments; draw(child, multiply(tuple(F(x) for x in affine), transform))
                else:
                    assert command in ['moveTo', 'lineTo', 'curveTo', 'qCurveTo', 'closePath', 'endPath'], command
                    pts = [point(tuple(F(x) for x in p), transform) if p is not None else None for p in arguments]
                    operations.append((command, pts))
            active.remove(glyph)
        draw(name, IDENTITY)
        points = [p for command, pts in operations for p in pts if p is not None]
        record = {'font_xref': self.xref, 'character_code': code, 'embedded_glyph_index': gid,
                  'embedded_glyph_name': name,
                  'exact_outline_commands': [[command, [matrix(p) if p is not None else None for p in pts]] for command, pts in operations],
                  'geometry': 'Every component matrix and Type2 drawing-stack coordinate is evaluated as a rational number. The retained points are the literal line/Bezier endpoints and control points after exact component transforms.'}
        self.points[code] = (points, record)
        return self.points[code]


def comparable(token):
    if token['type'] == 'array': return [comparable(x) for x in token['value']]
    if token['type'] == 'dictionary': return {k['value']:comparable(v) for k,v in token['value']}
    return token['value']


def pypdf_value(value):
    if isinstance(value, list): return [pypdf_value(x) for x in value]
    if isinstance(value, dict): return {str(k):pypdf_value(v) for k,v in value.items()}
    if isinstance(value, (pypdf.generic.TextStringObject, pypdf.generic.ByteStringObject)): return value.original_bytes
    if isinstance(value, (pypdf.generic.NumberObject, pypdf.generic.FloatObject)): return F(str(value))
    return str(value)

