#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import hashlib, re

KEY = 'OLPLinkScopeID'
def dig(raw):
    return hashlib.sha256(raw).hexdigest()

class Reader:
    def __init__(self,data):self.data=data;self.pos=0
    def take(self,n):
        assert 0<=n<=len(self.data)-self.pos,(self.pos,n,len(self.data))
        r=self.data[self.pos:self.pos+n];self.pos+=n;return r
    def u(self,n):return int.from_bytes(self.take(n),'big')
    def s(self,n):return int.from_bytes(self.take(n),'big',signed=True)
    def commands(self):
        while self.pos<len(self.data):
            start=self.pos;op=self.u(1);r={'opcode':op}
            if op<128:r.update(type='set_char',char=op)
            elif 128<=op<=131:r.update(type='set_char',char=self.u(op-127))
            elif op in (132,137):r.update(type='rule',height=self.s(4),width=self.s(4),advance=op==132)
            elif 133<=op<=136:r.update(type='put_char',char=self.u(op-132))
            elif op==138:r['type']='nop'
            elif op==139:r.update(type='bop',counters=[self.s(4) for _ in range(10)],previous=self.s(4))
            elif op==140:r['type']='eop'
            elif op==141:r['type']='push'
            elif op==142:r['type']='pop'
            elif 143<=op<=146:r.update(type='right',value=self.s(op-142))
            elif op==147:r['type']='right_w'
            elif 148<=op<=151:r.update(type='set_w',value=self.s(op-147))
            elif op==152:r['type']='right_x'
            elif 153<=op<=156:r.update(type='set_x',value=self.s(op-152))
            elif 157<=op<=160:r.update(type='down',value=self.s(op-156))
            elif op==161:r['type']='down_y'
            elif 162<=op<=165:r.update(type='set_y',value=self.s(op-161))
            elif op==166:r['type']='down_z'
            elif 167<=op<=170:r.update(type='set_z',value=self.s(op-166))
            elif 171<=op<=234:r.update(type='font',number=op-171)
            elif 235<=op<=238:r.update(type='font',number=self.u(op-234))
            elif 239<=op<=242:
                n=self.u(op-238);a=self.pos;b=self.take(n)
                r.update(type='special',payload_interval=[a,self.pos],literal_latin1=b.decode('latin1'))
            elif 243<=op<=246:
                number=self.u(op-242);checksum=self.u(4);scale=self.u(4);design=self.u(4);a=self.u(1);b=self.u(1)
                r.update(type='font_definition',number=number,checksum=checksum,scale=scale,design=design,
                         area_latin1=self.take(a).decode('latin1'),name_latin1=self.take(b).decode('latin1'))
            elif op==247:
                version=self.u(1);num=self.u(4);den=self.u(4);mag=self.u(4);n=self.u(1)
                r.update(type='preamble',version=version,num=num,den=den,mag=mag,comment_latin1=self.take(n).decode('latin1'))
                assert start==0 and version==7
            elif op==248:
                r.update(type='postamble',last_bop=self.s(4),num=self.u(4),den=self.u(4),mag=self.u(4),
                         largest_height=self.u(4),largest_width=self.u(4),max_stack=self.u(2),page_count=self.u(2))
            elif op==249:
                r.update(type='postpost',postamble=self.u(4),version=self.u(1));assert r['version']==7
                padding=self.take(len(self.data)-self.pos);assert len(padding)>=4 and set(padding)=={223}
                r['padding_bytes']=len(padding)
            elif op in (250,251):r.update(type='reflection',begin=op==250)
            elif op==252:
                number=self.s(4);size=self.s(4);flags=self.u(2);n=self.u(1);name=self.take(n).decode('utf8');face=self.u(4)
                assert flags&~0x7300==0,hex(flags)
                r.update(type='native_font_definition',number=number,size=size,flags=flags,name=name,face_index=face)
                for bit,label in [(0x0200,'color'),(0x1000,'extend'),(0x2000,'slant'),(0x4000,'embolden')]:
                    if flags&bit:r[label]=self.u(4)
            elif op in (253,254):
                r['type']='native_glyphs'
                if op==254:
                    n=self.u(2);txt=self.take(n*2);r['actual_text_utf16be_hex']=txt.hex();r['actual_text']=txt.decode('utf-16be')
                width=self.s(4);n=self.u(2);offsets=[[self.s(4),self.s(4)] for _ in range(n)];gids=[self.u(2) for _ in range(n)]
                r.update(width=width,offsets=offsets,glyph_ids=gids)
            elif op==255:r.update(type='ptex_direction',direction=self.u(1))
            else:raise AssertionError((start,op))
            r['byte_interval']=[start,self.pos]
            yield r
        assert self.pos==len(self.data)

def inverse(observed,operations):
 data=observed
 for op in reversed(operations):
  a,z=op['new_interval'];new=data[a:z];assert dig(new)==op['new_bytes_sha256']
  if op['kind']=='annotation_dictionary_id':
   width=op['new_opcode']-238;payload=new[1+width:];at=op['payload_insertion_offset'];insert=op['inserted_ascii'].encode('ascii');assert payload[at:at+len(insert)]==insert;oldpayload=payload[:at]+payload[at+len(insert):];assert dig(oldpayload)==op['old_payload_sha256'];old=bytes([op['old_opcode']])+len(oldpayload).to_bytes(op['old_opcode']-238,'big')+oldpayload
  elif op['kind']=='absolute_pointer':old=op['old_value'].to_bytes(4,'big',signed=op['signed'])
  elif op['kind']=='postpost_padding':old=bytes([223])*op['old_padding_bytes']
  else:raise AssertionError(op['kind'])
  assert dig(old)==op['old_bytes_sha256'];data=data[:a]+old+data[z:]
 return data


def transform(source):
 out=bytearray();operations=[];bops={};post={};pages=0;scope=0;partition=hashlib.sha256();previous=-1
 def patch(kind,old_interval,new_interval,old,new,**values):
  operations.append({'kind':kind,'old_interval':old_interval,'new_interval':new_interval,'old_bytes_sha256':dig(old),'new_bytes_sha256':dig(new),**values})
 for command in Reader(source).commands():
  a,z=command['byte_interval'];raw=source[a:z];partition.update(raw);start=len(out);t=command['type']
  if t=='special' and command['literal_latin1'].startswith('pdf:bann'):
   payload=source[slice(*command['payload_interval'])];prefix=b'pdf:bann<<';assert payload.startswith(prefix) and payload.endswith(b'>>');assert b'/'+KEY.encode() not in payload;scope+=1;added=(' /'+KEY+' '+str(scope)+' ').encode('ascii');at=len(prefix);successor=payload[:at]+added+payload[at:];width=max(command['opcode']-238,max(1,(len(successor).bit_length()+7)//8));assert width<=4;new=bytes([238+width])+len(successor).to_bytes(width,'big')+successor;out.extend(new)
   patch('annotation_dictionary_id',[a,z],[start,len(out)],raw,new,scope_id=scope,physical_page=pages,old_opcode=command['opcode'],new_opcode=238+width,payload_insertion_offset=at,inserted_ascii=added.decode(),old_payload_sha256=dig(payload),old_payload_bytes=len(payload),new_payload_bytes=len(successor))
  elif t in ['bop','postamble','postpost']:
   if t=='bop':
    pages+=1;assert command['previous']==previous;previous=a;old=command['previous'];value=-1 if old==-1 else bops[old];offset=41;signed=True;bops[a]=start
   elif t=='postamble':old=command['last_bop'];value=bops[old];offset=1;signed=True;post[a]=start;assert command['page_count']==pages
   else:old=command['postamble'];value=post[old];offset=1;signed=False
   new=bytearray(raw);new[offset:offset+4]=value.to_bytes(4,'big',signed=signed)
   if old!=value:patch('absolute_pointer',[a+offset,a+offset+4],[start+offset,start+offset+4],raw[offset:offset+4],bytes(new[offset:offset+4]),field={'bop':'previous','postamble':'last_bop','postpost':'postamble'}[t],old_value=old,new_value=value,signed=signed)
   if t=='postpost':
    oldpad=command['padding_bytes'];newpad=4+(-(start+6+4))%4;new=bytearray(new[:6])+bytearray([223])*newpad
    if newpad!=oldpad:patch('postpost_padding',[a+6,z],[start+6,start+6+newpad],raw[6:],bytes(new[6:]),old_padding_bytes=oldpad,new_padding_bytes=newpad)
   out.extend(new)
  else:out.extend(raw)
 assert partition.hexdigest()==dig(source);observed=bytes(out);operations.sort(key=lambda r:r['new_interval']);assert all(x['new_interval'][1]<=y['new_interval'][0] for x,y in zip(operations,operations[1:]));assert inverse(observed,operations)==source;assert len(observed)%4==0
 # The independent complete parser verifies every observed command boundary and pointer.
 previous=-1;postoffset=None;observedpages=0;ids=[]
 for c in Reader(observed).commands():
  if c['type']=='bop':assert c['previous']==previous;previous=c['byte_interval'][0];observedpages+=1
  elif c['type']=='postamble':assert c['last_bop']==previous and c['page_count']==observedpages;postoffset=c['byte_interval'][0]
  elif c['type']=='postpost':assert c['postamble']==postoffset
  elif c['type']=='special' and c['literal_latin1'].startswith('pdf:bann'):
   matches=re.findall(r'/'+KEY+r' ([0-9]+) ',c['literal_latin1']);assert len(matches)==1;ids.append(int(matches[0]))
 assert observedpages==pages and ids==list(range(1,scope+1));return observed,operations,{'physical_pages':pages,'annotation_dictionaries':scope,'every_source_byte_partitioned':True,'exact_inverse_verified':True,'all_observed_absolute_pointers_verified':True}

def special(payload):
    width = max(1, (len(payload).bit_length() + 7) // 8)
    return bytes([238 + width]) + len(payload).to_bytes(width, 'big') + payload


def mark(source):
    out = bytearray()
    operations = []
    bops = {}
    post = {}
    page = 0
    previous = -1
    active = None
    counts = {'starts': 0, 'ends': 0, 'page_crossings': 0, 'rejected_nested_begins': 0, 'unmatched_ends': 0}

    def insert(payload):
        raw = special(payload)
        start = len(out)
        out.extend(raw)
        operations.append({'kind': 'marked_content_insertion', 'new_interval': [start, len(out)],
                           'new_sha256': dig(raw), 'literal_ascii': payload.decode()})

    for command in Reader(source).commands():
        a, z = command['byte_interval']
        raw = source[a:z]
        kind = command['type']
        literal = command.get('literal_latin1', '')
        if kind == 'special' and literal.startswith('pdf:eann'):
            if active is not None:
                insert(b'pdf:code EMC')
                counts['ends'] += 1
                active = None
            else:
                counts['unmatched_ends'] += 1
        if kind == 'eop' and active is not None:
            insert(b'pdf:code EMC')
            counts['page_crossings'] += 1
        start = len(out)
        if kind in ['bop', 'postamble', 'postpost']:
            if kind == 'bop':
                page += 1
                assert command['previous'] == previous
                previous = a
                old = command['previous']
                value = -1 if old == -1 else bops[old]
                offset, signed = 41, True
                bops[a] = start
            elif kind == 'postamble':
                old = command['last_bop']
                value = bops[old]
                offset, signed = 1, True
                post[a] = start
                assert command['page_count'] == page
            else:
                old = command['postamble']
                value = post[old]
                offset, signed = 1, False
            raw = bytearray(raw)
            raw[offset:offset+4] = value.to_bytes(4, 'big', signed=signed)
            if old != value:
                operations.append({'kind': 'absolute_pointer', 'new_interval': [start+offset, start+offset+4],
                                   'old_value': old, 'new_value': value, 'signed': signed})
            if kind == 'postpost':
                oldpad = command['padding_bytes']
                newpad = 4 + (-(start+6+4)) % 4
                raw = raw[:6] + bytes([223]) * newpad
                if newpad != oldpad:
                    operations.append({'kind': 'postpost_padding', 'new_interval': [start+6, start+6+newpad],
                                       'old_padding_bytes': oldpad, 'new_padding_bytes': newpad})
        out.extend(raw)
        if kind == 'bop' and active is not None:
            insert(('pdf:code /OLPLink << /ID ' + str(active) + ' >> BDC').encode())
        if kind == 'special' and literal.startswith('pdf:bann'):
            ids = re.findall(r'/OLPLinkScopeID ([0-9]+) ', literal)
            assert len(ids) == 1
            if active is None:
                active = int(ids[0])
                insert(('pdf:code /OLPLink << /ID ' + str(active) + ' >> BDC').encode())
                counts['starts'] += 1
            else:
                counts['rejected_nested_begins'] += 1
    assert active is None
    result = bytes(out)
    inverse = result
    operations.sort(key=lambda x: x['new_interval'])
    assert all(x['new_interval'][1] <= y['new_interval'][0] for x, y in zip(operations, operations[1:]))
    for op in reversed(operations):
        a, z = op['new_interval']
        if op['kind'] == 'marked_content_insertion':
            assert dig(inverse[a:z]) == op['new_sha256']
            old = b''
        elif op['kind'] == 'absolute_pointer':
            assert int.from_bytes(inverse[a:z], 'big', signed=op['signed']) == op['new_value']
            old = op['old_value'].to_bytes(4, 'big', signed=op['signed'])
        else:
            assert inverse[a:z] == bytes([223]) * op['new_padding_bytes']
            old = bytes([223]) * op['old_padding_bytes']
        inverse = inverse[:a] + old + inverse[z:]
    assert inverse == source
    list(Reader(result).commands())
    return result, operations, counts

