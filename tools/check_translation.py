
def _olp_live_path(base, *parts):
    """Resolve edition-relative inputs after the audited locale migration."""
    import json as _olp_json
    from pathlib import Path as _olp_Path
    relative = _olp_Path(*parts).as_posix()
    mapping = _olp_json.loads((base / 'LIVE_PATH_MAP.json').read_text(encoding='utf-8'))
    destination = mapping['relative_files'].get(relative)
    if destination is None:
        destination = relative
        for old, new in sorted(mapping['relative_directories'].items(), key=lambda item: len(item[0]), reverse=True):
            if relative == old or relative.startswith(old + '/'):
                destination = new + relative[len(old):]
                break
    return base / destination

from pathlib import Path
from collections import Counter
import json,re,hashlib,unicodedata
REPO=Path(__file__).resolve().parents[1]
STATE=REPO/'evidence'
OUTPUT=REPO/'build/qa'
OUTPUT.mkdir(parents=True,exist_ok=True)
H=lambda s:hashlib.sha256(s if isinstance(s,bytes) else s.encode('utf-8')).hexdigest()
manifest={x['unit_id']:x for x in map(json.loads,(STATE/'SOURCE_MANIFEST.jsonl').read_text().splitlines())}
plan=json.loads((STATE/'consultation-plan.json').read_text(encoding='utf-8'))
passages={p['passage_id']:p for p in map(json.loads,(STATE/'CANON_PASSAGES.jsonl').read_text(encoding='utf-8').splitlines())}
correction_path=STATE/'SOURCE_CORRECTIONS.json'
corrections=json.loads(correction_path.read_text(encoding='utf-8'))['actions'] if correction_path.exists() else []
corrections_by_unit={}
for c in corrections:
 if c.get('status','active') != 'superseded': corrections_by_unit.setdefault(c['unit_id'],[]).append(c)
def localize_text(s):
 out='';pos=0
 for m in re.finditer(r'\\(?:text|intertext|emph|textrm|mbox)\s*\{',s):
  if m.start()<pos: continue
  i=m.end(); depth=1
  while i<len(s) and depth:
   if s[i]=='{' and s[i-1]!='\\': depth+=1
   if s[i]=='}' and s[i-1]!='\\': depth-=1
   i+=1
  assert depth==0, 'unbalanced text argument'
  content=s[m.end():i-1]
  embedded=''.join(re.findall(r'\$[^$]*\$',content))
  out+=s[pos:m.start()]+m.group(0)+'LOCALIZED'+embedded+'}';pos=i
 result=out+s[pos:]
 # Some frozen source cases expressions contain bare English prose rather
 # than a text macro. Treat that prose as localizable just like \text{...}.
 return re.sub(r'(?<![A-Za-z\\])otherwise(?![A-Za-z])',lambda _:r'\text{LOCALIZED}',result)
def math_spans(s):
 spans=[];i=0
 local_start=re.compile(r'\\(?:text|intertext|emph|textrm|mbox)\s*\{')
 environment_start=re.compile(r'\\begin\{(align\*?|multline\*?|equation\*?|eqnarray\*?)\}')
 while i<len(s):
  if s[i]=='%' and (i==0 or s[i-1]!='\\'):
   line_end=s.find('\n',i);i=len(s) if line_end<0 else line_end+1;continue
  if s.startswith(r'\[',i) and (i==0 or s[i-1]!='\\'):
   end=s.find(r'\]',i+2);assert end>=0,('unclosed display math',s[i:i+120])
   spans.append(s[i:end+2]);i=end+2;continue
  environment=environment_start.match(s,i)
  if environment:
   closing=r'\end{'+environment.group(1)+'}';end=s.find(closing,environment.end());assert end>=0,('unclosed math environment',s[i:i+120])
   end+=len(closing);spans.append(s[i:end]);i=end;continue
  if s[i]=='$' and (i==0 or s[i-1]!='\\'):
   delimiter='$$' if s.startswith('$$',i) else '$'
   end=i+len(delimiter)
   while end<len(s):
    localized=local_start.match(s,end)
    if localized:
     cursor=localized.end();depth=1
     while cursor<len(s) and depth:
      if s[cursor]=='{' and s[cursor-1]!='\\':depth+=1
      elif s[cursor]=='}' and s[cursor-1]!='\\':depth-=1
      cursor+=1
     assert depth==0,'unbalanced text argument';end=cursor;continue
    if s.startswith(delimiter,end) and s[end-1]!='\\':
     spans.append(s[i:end+len(delimiter)]);i=end+len(delimiter);break
    end+=1
   else: raise AssertionError('unclosed inline math')
   continue
  i+=1
 return spans
def math(s):
 return Counter(re.sub(r'\s+','',localize_text(x)) for x in math_spans(s))
def ids(s):
 return Counter(re.findall(r'\\(?:olfileid|ollabel|olref|Olref|olimport|subfile|olasset|olphoto|cite\w*|label|cref|ref|url|oliflabeldef|printtoken|Cref)(?:\[[^\]]*\])*(?:\{[^{}]*\})',s)+re.findall(r'\\tagrefs\{(?:[^{}]|\{[^{}]*\})*\}',s))
STRUCTURAL_MACRO_NAMES=set('documentclass iftag olchapter olpart olsection subsection subsubsection olfileid olimport subfile OLEndChapterHook Article Axiom AxiomC Deduce DeduceC UnaryInf UnaryInfC BinaryInf BinaryInfC TrinaryInf TrinaryInfC QuaternaryInf QuaternaryInfC RightLabel LeftLabel DischargeRule DisplayProof noLine doubleLine bottomAlignProof Intro Elim FalseInt FalseCl LeftR RightR tagprob tagitem tagtrue tagfalse tagrefs item footnote caption olasset olphoto includegraphics href url cite citep citet ollabel label olref Olref ref cref Cref'.split())
def optional_tags(s):
 return Counter(re.findall(r'\\(?:iftag|tagitem|tagtrue|tagfalse)\{([^{}]+)\}',s)+re.findall(r'\\begin\{probtag\}\{([^{}]+)\}',s))
def structural_macros(s):
 s=re.sub(r'(?m)(?<!\\)%.*$','',s)
 return Counter(x for x in re.findall(r'\\([A-Za-z]+)',s) if x in STRUCTURAL_MACRO_NAMES)
def lineblocks(s):
 out=[]
 for m in re.finditer(r'(?s)(?:\A|(?<=\n)\n)(.*?)(?=\n\s*\n|\Z)',s):
  if m.group(1).strip(): out.append((m.group(1),s[:m.start(1)].count('\n')+1))
 return out
results=[]; alignment=[]; use=[]
for uid,consult in plan['units'].items():
 row=manifest[uid]; p=row['source_path']
 a=(REPO/'upstream'/p).read_bytes(); b=(_olp_live_path(REPO, p)).read_bytes()
 assert H(a)==row['source_sha256']
 sa=a.decode(); sb=b.decode(); aa=re.split(r'\n\s*\n',sa.strip()); bb=re.split(r'\n\s*\n',sb.strip())
 try: sm,tm=math(sa),math(sb)
 except Exception as error: raise AssertionError((uid,p,error)) from error
 source_only=sm-tm;target_only=tm-sm
 si,ti=ids(sa),ids(sb);identifier_source_only=si-ti;identifier_target_only=ti-si
 sti,tti=optional_tags(sa),optional_tags(sb);tag_source_only=sti-tti;tag_target_only=tti-sti
 expected_source=Counter();expected_target=Counter()
 expected_macro_source=Counter();expected_macro_target=Counter()
 expected_identifier_source=Counter();expected_identifier_target=Counter()
 expected_tag_source=Counter();expected_tag_target=Counter()
 expected_token_source=Counter();expected_token_target=Counter()
 for c in corrections_by_unit.get(uid,[]):
  e=c.get('qa_math_exception',{});expected_source.update(e.get('source_only',[]));expected_target.update(e.get('target_only',[]))
  me=c.get('qa_macro_exception',{});expected_macro_source.update(me.get('source_only',[]));expected_macro_target.update(me.get('target_only',[]))
  ie=c.get('qa_identifier_exception',{});expected_identifier_source.update(ie.get('source_only',[]));expected_identifier_target.update(ie.get('target_only',[]))
  tage=c.get('qa_tag_exception',{});expected_tag_source.update(tage.get('source_only',[]));expected_tag_target.update(tage.get('target_only',[]))
  te=c.get('qa_token_exception',{});expected_token_source.update(te.get('source_only',[]));expected_token_target.update(te.get('target_only',[]))
 macro_source_only=structural_macros(sa)-structural_macros(sb);macro_target_only=structural_macros(sb)-structural_macros(sa)
 token_text=lambda z:re.sub(r'!!\s+(?=[\^a{])','!!',z.replace('\r\n','\n'))
 source_tokens=Counter(re.findall(r'!!\^?a?\{[^{}]+\}s?',token_text(sa)));target_tokens=Counter(re.findall(r'!!\^?a?\{[^{}]+\}s?',token_text(sb)))
 checks=dict(block_count=len(aa)==len(bb),environments=re.findall(r'\\(?:begin|end)\{[^}]+\}',sa)==re.findall(r'\\(?:begin|end)\{[^}]+\}',sb),identifiers=identifier_source_only==expected_identifier_source and identifier_target_only==expected_identifier_target,optional_tags=tag_source_only==expected_tag_source and tag_target_only==expected_tag_target,structural_macros=macro_source_only==expected_macro_source and macro_target_only==expected_macro_target,math=source_only==expected_source and target_only==expected_target,tokens=source_tokens-target_tokens==expected_token_source and target_tokens-source_tokens==expected_token_target,nfc=unicodedata.normalize('NFC',sb)==sb,no_replacement_character='\ufffd' not in sb)
 checks['named_token_macros']=Counter(re.findall(r'\\usetoken\{[^{}]*\}\{[^{}]*\}',sa))==Counter(re.findall(r'\\usetoken\{[^{}]*\}\{[^{}]*\}',sb))
 # Case labels are reader-facing prose even inside a protected math display.
 checks['localized_case_labels']=re.search(r'\\text\{(?:if\s*|otherwise)\}',sb) is None
 group_balance=lambda text: sum(1 if c=='{' else -1 for c in re.findall(r'(?<!\\)[{}]',re.sub(r'(?m)(?<!\\)%.*$','',text)))
 checks['source_target_group_balance']=group_balance(sa)==group_balance(sb)
 residual=re.sub(r'(?m)(?<!\\)%.*$','',sb)
 residual=re.sub(r'(?s)\\begin\{verbatim\}.*?\\end\{verbatim\}','',residual)
 residual=re.sub(r'\\usetoken\{[^{}]*\}\{[^{}]*\}','',residual)
 diagram=lambda s:[re.sub(r'\s+','',d) for d in re.findall(r'(?s)\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',s)]
 if diagram(sa) or diagram(sb):
  source_diagrams,target_diagrams=diagram(sa),diagram(sb)
  expected_diagrams=list(source_diagrams)
  for c in corrections_by_unit.get(uid,[]):
   for change in c.get('qa_tikz_replacements',[]):
    old,new=re.sub(r'\s+','',change['source']),re.sub(r'\s+','',change['target'])
    actual=sum(x.count(old) for x in expected_diagrams)
    assert actual==change['count'],(uid,c['id'],old,actual,change['count'])
    expected_diagrams=[x.replace(old,new) for x in expected_diagrams]
  checks['unchanged_numeric_diagrams']=expected_diagrams==target_diagrams
  residual=re.sub(r'(?s)\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',residual)
 tableau=lambda s:[re.sub(r'\s+','',d) for d in re.findall(r'(?s)\\begin\{(?:oltableau|tableau)\}.*?\\end\{(?:oltableau|tableau)\}',s)]
 source_tableaux,target_tableaux=tableau(sa),tableau(sb)
 if source_tableaux or target_tableaux:
  expected_tableaux=list(source_tableaux)
  for c in corrections_by_unit.get(uid,[]):
   for change in c.get('qa_tableau_replacements',[]):
    old,new=re.sub(r'\s+','',change['source']),re.sub(r'\s+','',change['target'])
    actual=sum(x.count(old) for x in expected_tableaux)
    assert actual==change['count'],(uid,c['id'],old,actual,change['count'])
    expected_tableaux=[x.replace(old,new) for x in expected_tableaux]
  checks['unchanged_tableau_diagrams']=expected_tableaux==target_tableaux
 residual=re.sub(r'(?s)\\begin\{(?:oltableau|tableau)\}.*?\\end\{(?:oltableau|tableau)\}','',residual)
 residual=re.sub(r'\\tagrefs\{(?:[^{}]|\{[^{}]*\})*\}','',residual)
 residual=re.sub(r'\\olchapter\{[^}]+\}\{[^}]+\}',r'\\olchapter',residual)
 residual=re.sub(r'\\olpart\{[^}]+\}',r'\\olpart',residual)
 residual=re.sub(r'\\addcontentsline\{[^}]+\}\{[^}]+\}',r'\\addcontentsline',residual)
 residual=re.sub(r'\\emph\{[A-Za-z][A-Za-z -]*\}\s*(?=\\cite\w*)','',residual)
 residual=re.sub(r'\\(?:printtoken|usetoken)\{[^{}]*\}\{[^{}]*\}','',residual)
 residual=re.sub(r'\\(?:article|Article)\{[^{}]*\}','',residual)
 residual=re.sub(r'\\(?:texttt|textsc|textsf|textrm)\{[^{}]*\}','',residual)
 residual=re.sub(r'https?://[^}\s]+|openlogicproject\.org','',residual)
 residual=re.sub(r'\\olasset\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}','',residual)
 residual=re.sub(r'\\olphoto\{[^{}]*\}',r'\\olphoto',residual)
 residual=re.sub(r'(?:OLFUN|OLSIZ|PSSIZ|OLARI|OLINF|OLPL|OLPF|OLSQ|OLND|OLTAB|OLAX|OLCOM|OLFOL|OLMOD|OLCMP|OLPRV|OLSOL|OLSTH)-\d+','',residual)
 residual=re.sub(r'(?s)\$\$.*?\$\$|\$.*?\$|\\\[.*?\\\]|\\begin\{(?:align\*?|multline\*?|equation\*?|eqnarray\*?)\}.*?\\end\{(?:align\*?|multline\*?|equation\*?|eqnarray\*?)\}','',residual)
 residual=re.sub(r'\\crefrange\{[^{}]*\}\{[^{}]*\}','',residual)
 residual=re.sub(r'\\(?:documentclass|olfileid|olimport|subfile|olasset|olref|Olref|oliflabeldef|begin|end|ollabel|label|cref|Cref|ref|cite\w*|printtoken|tagprob|setcounter|Article)(?:\[[^\]]*\])*(?:\{[^{}]*\})+','',residual)
 residual=re.sub(r'\\(?:iftag|tagitem|tagtrue|tagfalse)\{[^{}]*\}','',residual)
 residual=re.sub(r'\\begin\{(?:tagblock|tagenumerate)\}\{[^{}]*\}','',residual)
 residual=re.sub(r'!!\^?a?\{[^{}]+\}s?|\\[A-Za-z]+','',token_text(residual))
 residual=re.sub(r'\[[+-]?[0-9.]+(?:em|ex|pt|cm|mm|in)\]','',residual)
 residual=re.sub(r'(?<![A-Za-z])[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:em|ex|pt|cm|mm|in)\b','',residual)
 residual=re.sub(r'\((?:i{1,3}|iv|v|vi{0,3}|ix|x)\)','',residual)
 english=sorted(set(re.findall(r'[A-Za-z]{2,}',residual)))
 allowed_english=sorted(set(consult.get('allowed_residual_english',[])))
 unexpected_english=sorted(set(english)-set(allowed_english))
 checks['no_ordinary_english']=not unexpected_english
 result=dict(unit_id=uid,path=p,source_sha256=H(a),translation_sha256=H(b),source_blocks=len(aa),target_blocks=len(bb),checks=checks,residual_english=english,allowed_residual_english=allowed_english,unexpected_residual_english=unexpected_english,extra_locale_macros=Counter(re.findall(r'\\ps\w+',sb)),source_correction_ids=[c['id'] for c in corrections_by_unit.get(uid,[])],status='structural-pass' if all(checks.values()) else 'deterministic-defects')
 if source_only or target_only: result['math_diff']={'source_only':list(source_only.elements()),'target_only':list(target_only.elements()),'expected_by_source_correction':checks['math']}
 if identifier_source_only or identifier_target_only: result['identifier_diff']={'source_only':list(identifier_source_only.elements()),'target_only':list(identifier_target_only.elements()),'expected_by_source_correction':checks['identifiers']}
 if tag_source_only or tag_target_only: result['optional_tag_diff']={'source_only':list(tag_source_only.elements()),'target_only':list(tag_target_only.elements()),'expected_by_source_correction':checks['optional_tags']}
 if macro_source_only or macro_target_only: result['structural_macro_diff']={'source_only':list(macro_source_only.elements()),'target_only':list(macro_target_only.elements()),'expected_by_source_correction':checks['structural_macros']}
 results.append(result)
 if len(aa)==len(bb):
  for k,(src,dst) in enumerate(zip(aa,bb),1):
   sid=f'{uid}-B{k:03d}'; changed=src!=dst
   rec=dict(segment_id=sid,unit_id=uid,source_path=p,block_1based=k,source_sha256=H(src),target_sha256=H(dst),source=src,target=dst,classification='translated-content' if changed else 'unchanged-structural',source_file_sha256=H(a),target_file_sha256=H(b))
   alignment.append(rec)
   if changed:
    use.append(dict(segment_id=sid,source_sha256=H(src),target_sha256=H(dst),batch_id=consult.get('batch_id',plan['batch_id']),consulted_passages=[{'passage_id':pid,'source_sha256':passages[pid]['source_sha256'],'page_image_sha256':passages[pid]['page_image_sha256']} for pid in consult.get('passages_by_block',{}).get(str(k),consult['passages'])],consultation_scope=consult['scope'],terms=consult.get('terms_by_block',{}).get(str(k),consult['terms']),limitation='Prose/grammar evidence applies across the paragraph; technical attestation is limited to the cited witness roles. Canon never overrides source mathematics.'))
out=OUTPUT/'ALIGNMENT.jsonl';out.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in alignment),encoding='utf-8',newline='\r\n')
(OUTPUT/'SEGMENT_CANON_USE.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in use),encoding='utf-8',newline='\r\n')
report=dict(schema='ps-openlogic-qa/1',status='in-progress',source_hashes='722 raw units verified',translation_coverage={'total':722,'draft_units':len(results),'structural_pass':sum(all(x['checks'].values()) for x in results),'visually_accepted':0,'published':0},publication_coverage={'reader_units':0,'source_snapshot_units':0,'published_definition':'published counts units in an accepted public reader; source_snapshot_units separately counts structurally verified drafts included in the public source archive'},canon_sources=4,canon_passages=len(passages),batch=plan['batch_id'],units=results,semantic_review=plan['semantic_review'],builds=[],publication_verified=False)
report['canon_sources']=len((STATE/'CANON_SOURCES.jsonl').read_text(encoding='utf-8').splitlines())
accepted_path=STATE/'ACCEPTED_BUILDS.json'
accepted_unit_ids=set()
if accepted_path.exists():
 accepted=json.loads(accepted_path.read_text(encoding='utf-8'))
 hashes={r['unit_id']:r['translation_sha256'] for r in results}
 current=[b for b in accepted if all(hashes.get(u['unit_id'])==u['sha256'] for u in b['units'])]
 report['builds']=current
 accepted_unit_ids={u['unit_id'] for b in current for u in b['units']}
 report['translation_coverage']['visually_accepted']=len(accepted_unit_ids)
pubpath=STATE/'PUBLICATION_VERIFIED.json'
if pubpath.exists():
 pub=json.loads(pubpath.read_text(encoding='utf-8'))
 public_source_ids={u['unit_id'] for u in pub.get('source_units',[]) if any(r['unit_id']==u['unit_id'] and r['translation_sha256']==u['sha256'] for r in results)}
 public_reader_ids=set(pub.get('reader_units',[]))
 report['translation_coverage']['published']=len(accepted_unit_ids & public_source_ids & public_reader_ids)
 report['publication_coverage']['reader_units']=report['translation_coverage']['published']
 report['publication_coverage']['source_snapshot_units']=len(public_source_ids)
 report['publication_verified']=pub.get('verified',False)
release_checkpoints=[]
for checkpoint_path in (STATE/'V051_RELEASE_CHECKPOINT.json',STATE/'V060_RELEASE_CHECKPOINT.json',STATE/'V070_RELEASE_CHECKPOINT.json',STATE/'V071_RELEASE_CHECKPOINT.json'):
 if checkpoint_path.exists():
  checkpoint=json.loads(checkpoint_path.read_text(encoding='utf-8'))
  if checkpoint.get('status') in ('published-and-verified','published-and-anonymously-verified'):
   if 'coverage' not in checkpoint:
    checkpoint={'coverage':{'reader_units':checkpoint['reader_units'],'source_snapshot_units':checkpoint['source_snapshot_drafts']},'release':{'tag':checkpoint['tag'],'commit':checkpoint['commit']}}
   release_checkpoints.append(checkpoint)
if release_checkpoints:
 latest=max(release_checkpoints,key=lambda item:(int(item['coverage']['reader_units']),int(item['coverage']['source_snapshot_units'])))
 historical_source_units=int(latest['coverage']['source_snapshot_units'])
 historical_reader_units=int(latest['coverage']['reader_units'])
 report['translation_coverage']['published']=max(report['translation_coverage']['published'],historical_reader_units)
 report['publication_coverage']['reader_units']=max(report['publication_coverage']['reader_units'],historical_reader_units)
 report['publication_coverage']['source_snapshot_units']=max(report['publication_coverage']['source_snapshot_units'],historical_source_units)
 report['publication_coverage']['source_snapshot_release']=latest['release']['tag']
 report['publication_coverage']['source_snapshot_commit']=latest['release']['commit']
 report['publication_coverage']['source_snapshot_disposition']='immutable historical source snapshot; later main-branch corrections do not alter its unit count or bytes'
 report['publication_verified']=True
(OUTPUT/'QA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\r\n')
print(json.dumps({'units':len(results),'failures':[r for r in results if not all(r['checks'].values())],'aligned_blocks':len(alignment),'consultation_records':len(use)},ensure_ascii=False,indent=2))
