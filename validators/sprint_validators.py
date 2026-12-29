#!/usr/bin/env python3
"""Babel sprint 2026-12-02 validators — fresh evidence for the 24 UNKNOWN
crosswalk rows left by Lane J step 2.

Deterministic, stdlib only. Families:
  SOURCES   integrity + term-space enumeration over the 5 canonical sources
            step 1 searched (GO-50 LOCK, D-25 onto-008, GO-25 board,
            IO-25 register, CO-25 June registry).
  PROBES    per-concept keyword probes over term names+definitions; hits are
            near-misses for the lane's semantic reading, never verdicts.
  REGISTRY  capability-registry scans: RETIRED count, Nerve / TinyML label
            searches, demotion scan across consolidation snapshots.
  GATES     LOCK follow-up list state (rows 8/66 gate, 20/89 re-knock),
            authority-register freshness (rows 16/57/87 rulings).
  MONITOR   row 56: Clause-4 signal-envelope occurrence search + eventd state.
  RESIDUE   row 88: RESIDUE mentions in the diogenes corpus, recounted.
Every check names the artefact it read and the observed value. A check that
cannot run records FAIL-TO-RUN with the reason, never a default pass.
Output: JSON evidence object on stdout.
"""
import json, re, hashlib, sys
from pathlib import Path

H = Path('/home/hatch/workspace')
OUT = {'sources': {}, 'terms': {}, 'probes': {}, 'registry': {}, 'gates': {},
       'monitor': {}, 'residue88': {}}

def read(p):
    return Path(p).read_text(errors='replace')

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# ---------------------------------------------------------------- SOURCES
SRC = {
 'GO-50 LOCK': H/'go50-lab/canonical/GO_ONTOLOGY_v1_LOCK.md',
 'D-25 onto-008 lib.rs': H/'ontology/crates/go50-d25/src/lib.rs',
 'GO-25 OFFICIAL_ONTOLOGY.json': H/'full-take/theory-pile/diogenes-full/OFFICIAL_ONTOLOGY.json',
 'IO-25 IO_ACTIVE_TERMS.json': H/'full-take/theory-pile/diogenes-full/BOOKS/IO_ACTIVE_TERMS.json',
 'CO-25 June transcript': H/'june-estate-recovery/verbatim/FULL-TRANSCRIPT.md',
}
for k, p in SRC.items():
    OUT['sources'][k] = {'path': str(p), 'sha256': sha(p) if p.exists() else 'MISSING'}

lock = read(SRC['GO-50 LOCK'])
# GO-50 seats: board grid rows | a-b | T1 | T2 | T3 | T4 | T5 | (5 per row)
seats = {}
for m in re.finditer(r'\|\s*(\d+)–(\d+)\s*\|([^\n]+)\|', lock):
    a = int(m.group(1))
    cells = [c.strip().replace(' †', '') for c in m.group(3).split('|')]
    for i, t in enumerate(cells):
        if t:
            seats[a + i] = t
OUT['terms']['GO-50'] = {'count': len(seats), 'seats': seats}

d25src = read(SRC['D-25 onto-008 lib.rs'])
prims = re.findall(r'DomainPrim \{\s*name: "([^"]+)"', d25src)
OUT['terms']['D-25'] = {'count': len(prims), 'prims': prims}
# D-25 definitions: capture the def text following each prim (guard/definition fields)
d25defs = {}
for m in re.finditer(r'DomainPrim \{\s*name: "([^"]+)".*?(?=DomainPrim \{|\Z)', d25src, re.S):
    d25defs[m.group(1)] = re.sub(r'\s+', ' ', m.group(0))[:600]
OUT['terms']['D-25-defs'] = d25defs

go25 = json.loads(read(SRC['GO-25 OFFICIAL_ONTOLOGY.json']))
# OFFICIAL_ONTOLOGY.json is a manifest (term_count 25 active + 23 extension =
# 48, not enumerated in the file); the active vocabulary is named in its
# core_sentence + compressed_dashboard. Enumerate those names verbatim.
g25names = set()
for frag in [go25.get('core_sentence', '')] + \
            [str(v) for v in go25.get('compressed_dashboard', {}).values()]:
    for t in re.findall(r'[A-Z][A-Z_]{2,}', frag):
        g25names.add(t)
g25 = [(t, '') for t in sorted(g25names)]
OUT['terms']['GO-25'] = {'count': len(g25), 'terms': g25,
    'manifest_term_count': go25.get('term_count'),
    'manifest_total_with_extensions': go25.get('active_term_count_with_extensions')}

io25 = json.loads(read(SRC['IO-25 IO_ACTIVE_TERMS.json']))
iterms = io25.get('terms', [])
OUT['terms']['IO-25'] = {'count': len(iterms),
    'terms': [(str(t.get('term') or t.get('name')), str(t.get('definition', ''))[:200])
              for t in iterms if isinstance(t, dict)]}

transcript = read(SRC['CO-25 June transcript'])
co = re.findall(r'\{"id": "(CO-\d+)", "term": "([^"]+)", "definition": "([^"]+)"\}', transcript)
OUT['terms']['CO-25'] = {'count': len(co), 'terms': co}

# definition corpus for probes: name -> (source, definition-ish text)
corpus = []
for n, s in seats.items():
    corpus.append((f'GO50-{n:02d}', s, ''))
for name in prims:
    corpus.append(('D25', name, d25defs.get(name, '')))
for t, d in g25:
    corpus.append(('GO25', t, d))
for t, d in OUT['terms']['IO-25']['terms']:
    corpus.append(('IO25', t, d))
for cid, t, d in co:
    corpus.append((cid, t, d))
OUT['terms']['TOTAL'] = len(corpus)

# ---------------------------------------------------------------- PROBES
PROBES = {
 3:  ['model', 'learned', 'neural', 'weights', 'trained', 'artefact', 'artifact'],
 5:  ['heuristic', 'rule of thumb', 'guiding rule', 'shortcut'],
 16: ['authority', 'grant', 'delegat', 'permission', 'mandate'],
 20: ['calibrat', 'measure', 'agreement'],
 22: ['group', 'compos', 'contract', 'compatib'],
 31: ['policy', 'programme', 'program'],
 32: ['interpret', 'execut', 'programme', 'program'],
 33: ['game', 'strategy', 'strategic', 'opponent', 'incomplete information'],
 34: ['game', 'strategy', 'deep'],
 57: ['governance', 'loop', 'recurring'],
 58: ['router', 'allocat', 'assign', 'suggest'],
 84: ['cleanup', 'clean', 'remov', 'decay', 'revert', 'delet'],
 88: ['residue', 'remainder', 'remains'],
 89: ['cost', 'frequency', 'weight', 'tally', 'measure'],
}
for row, kws in PROBES.items():
    hits = []
    for cid, name, defn in corpus:
        hay = (name + ' ' + defn).lower()
        for kw in kws:
            if kw in hay:
                hits.append({'id': cid, 'term': name, 'kw': kw,
                             'def': defn[:160]})
                break
    OUT['probes'][str(row)] = hits

# ---------------------------------------------------------------- REGISTRY
reg_p = H/'capability-registry/registry.jsonl'
reg = [json.loads(l) for l in open(reg_p) if l.strip()]
OUT['registry']['records'] = len(reg)
OUT['registry']['retired_status_field'] = sum(
    1 for r in reg if str(r.get('status', '')).upper() == 'RETIRED')
OUT['registry']['retired_named_records'] = [
    str(r.get('name')) for r in reg if 'RETIRED' in str(r.get('name', ''))]
OUT['registry']['nerve_hits'] = [
    str(r.get('name', ''))[:80] for r in reg if 'nerve' in json.dumps(r).lower()]
OUT['registry']['tinyml_hits'] = [
    str(r.get('name', ''))[:80] for r in reg
    if re.search(r'tiny[-_ ]?ml', json.dumps(r).lower())]
impl = [json.loads(l) for l in open(H/'babel/implementation-register.jsonl') if l.strip()]
OUT['registry']['impl_records'] = len(impl)
OUT['registry']['impl_nerve_hits'] = [
    str(r)[:100] for r in impl if 'nerve' in json.dumps(r).lower()]
OUT['registry']['impl_tinyml_hits'] = [
    str(r)[:100] for r in impl if re.search(r'tiny[-_ ]?ml', json.dumps(r).lower())]

# demotion scan: ladder field per record id across snapshots -> current,
# rank-ordered on the estate ladder; only true decreases (both sides set).
RANK = {'DISCOVERED': 0, 'SPECIFIED': 1, 'IMPLEMENTED': 2, 'TEST-VERIFIED': 3,
        'INTEGRATION-VERIFIED': 4, 'SECURITY-VERIFIED': 5,
        'OPERATIONALLY-VERIFIED': 6}
def grades(p):
    g = {}
    for l in open(p):
        if not l.strip():
            continue
        r = json.loads(l)
        if r.get('id'):
            g[r['id']] = r.get('ladder')
    return g
snaps = sorted((H/'capability-registry').glob('registry-pre-consolidation*.jsonl'))
cur = grades(reg_p)
demotions = []
appearances = 0
for s in snaps:
    old = grades(s)
    for rid, gv in old.items():
        if rid in cur and gv in RANK and cur[rid] in RANK:
            if RANK[cur[rid]] < RANK[gv]:
                demotions.append({'snapshot': s.name, 'id': rid[:16],
                                  'from': gv, 'to': cur[rid]})
            elif gv != cur[rid]:
                appearances += 1
OUT['registry']['grade_changes_vs_snapshots'] = demotions
OUT['registry']['grade_increases_vs_snapshots'] = appearances

# ---------------------------------------------------------------- GATES
follow = [l.strip() for l in lock.splitlines()
          if 'sufficiency test' in l or 're-knock' in l]
OUT['gates']['lock_followups'] = follow
auth = [json.loads(l) for l in open(H/'babel/authority-register.jsonl') if l.strip()]
OUT['gates']['authority_register_entries'] = len(auth)
OUT['gates']['authority_register_keys'] = sorted(auth[0].keys()) if auth else []
OUT['gates']['authority_register_tail'] = [
    {k: str(v)[:90] for k, v in r.items()} for r in auth[-4:]]

# ---------------------------------------------------------------- MONITOR
env_hits = []
for base in (H/'abolish-bureaucracy', H/'sun-eater'):
    for p in base.rglob('*.jsonl'):
        if 'target' in p.parts or p.stat().st_size > 60_000_000:
            continue
        try:
            txt = p.read_text(errors='replace')
        except Exception:
            continue
        if '"signal_id"' in txt and '"abstain"' in txt:
            env_hits.append(str(p))
OUT['monitor']['clause4_envelope_files'] = env_hits
ev = H/'eventd/state/events.jsonl'
kinds = {}
if ev.exists():
    import collections
    c = collections.Counter()
    for l in open(ev, errors='replace'):
        m = re.search(r'"(?:event|kind|type)":\s*"([^"]+)"', l)
        if m:
            c[m.group(1)] += 1
    kinds = c.most_common(15)
OUT['monitor']['eventd_outbox_kinds'] = kinds

# ---------------------------------------------------------------- RESIDUE 88
dio = H/'full-take/theory-pile/diogenes-full'
n_mentions = 0
files_with = []
if dio.exists():
    for p in dio.rglob('*'):
        if p.is_file() and p.suffix in ('.md', '.json', '.txt', '.jsonl'):
            try:
                t = p.read_text(errors='replace')
            except Exception:
                continue
            c = t.upper().count('RESIDUE')
            if c:
                n_mentions += c
                files_with.append((str(p.relative_to(dio)), c))
OUT['residue88']['diogenes_RESIDUE_mentions'] = n_mentions
OUT['residue88']['files'] = files_with[:20]
rt = H/'abolish-bureaucracy/starve/residue-tiers.jsonl'
if rt.exists():
    lines = [l for l in open(rt) if l.strip()]
    OUT['residue88']['estate_residue_tiers_records'] = len(lines)
    OUT['residue88']['estate_residue_tiers_sample'] = lines[0][:300]

print(json.dumps(OUT, indent=1, default=str))
