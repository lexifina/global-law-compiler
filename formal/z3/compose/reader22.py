#!/usr/bin/env python3
"""Independent reader: quantitative provisions on the assembleia de representantes
and list composition in one held record (JSON with pp[] of {path,text,...}).
Usage: python3 read_pt.py record.json > out.json   (stdlib only)"""
import json, sys, re, math, hashlib, datetime

W = {'um': 1, 'uma': 1, 'dois': 2, 'duas': 2, 'três': 3, 'quatro': 4, 'cinco': 5,
     'seis': 6, 'sete': 7, 'oito': 8, 'nove': 9, 'dez': 10}
FR = {'metade': 2, 'terço': 3, 'quarto': 4, 'quinto': 5, 'décimo': 10}
ORD = {'primeiro': 1, 'segundo': 2, 'terceiro': 3, 'quarto': 4, 'quinto': 5, 'sexto': 6}
MES = {m: i + 1 for i, m in enumerate('janeiro fevereiro março abril maio junho julho agosto '
                                      'setembro outubro novembro dezembro'.split())}
NUM = r'(\d+|um|uma|dois|duas|três|quatro|cinco|seis|sete|oito|nove|dez)'

def h(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def num(s): return int(s) if s.isdigit() else W.get(s)
def boff(t, i): return len(t[:i].encode('utf-8'))

RAW = open(sys.argv[1], 'rb').read()
D = json.loads(RAW.decode('utf-8'))
PP = D['pp']
OUT = {'source': {'file': sys.argv[1], 'file_sha256': hashlib.sha256(RAW).hexdigest(), 'act_id': D.get('act_id'), 'title': D.get('title'),
                  'meta_in_force_from': D.get('in_force_from'), 'n_provisions': len(PP)},
       'provisions': {}, 'params': {}, 'derived': {}, 'missing': []}

def art(n):
    """Statute article n (amended text), not an aditado n.º-A with the same path."""
    c = [p for p in PP if p.get('path') == ['art:%s' % n]]
    pure = [p for p in c if not re.search(r'-\s*A', p.get('label_raw') or '')]
    p = (pure or c or [None])[0]
    if p is not None:
        OUT['provisions'][str(n)] = {'prov_id': p.get('prov_id'), 'label_raw': p.get('label_raw'),
                                     'text_sha256': h(p['text']), 'bytes': len(p['text'].encode())}
    return p

def item(t, n):
    """(start,end) char span of numbered item 'n - ' in t, else whole text."""
    ms = list(re.finditer(r'(?m)^(\d+) - ', t))
    for k, m in enumerate(ms):
        if int(m.group(1)) == n:
            return m.start(), (ms[k + 1].start() if k + 1 < len(ms) else len(t))
    return None

def grab(name, n, rx, nr=None, conv=None, flags=0):
    """First provision with path art:n (amended statute article preferred over an
    aditado n.º-A or an amending-act article with the same path) where rx matches."""
    c = [p for p in PP if p.get('path') == ['art:%s' % n]]
    c.sort(key=lambda p: bool(re.search(r'-\s*A', p.get('label_raw') or '')))
    R = re.compile(rx, flags)
    for p in c:
        t = p['text']; lo, hi = (item(t, nr) or (0, 0)) if nr else (0, len(t))
        m = R.search(t, lo, hi)
        if not m: continue
        q = m.group(0)
        OUT['provisions'].setdefault(p.get('prov_id'), {'label_raw': p.get('label_raw'),
            'text_sha256': h(t), 'bytes': len(t.encode('utf-8'))})
        r = {'art': n, 'n': nr, 'prov_id': p.get('prov_id'), 'quote': q,
             'byte_span': [boff(t, m.start()), boff(t, m.end())], 'quote_sha256': h(q),
             'text_sha256': h(t)}
        b = t.encode('utf-8')[r['byte_span'][0]:r['byte_span'][1]].decode('utf-8')
        r['span_check'] = (b == q)
        if conv: r['value'] = conv(m)
        OUT['params'][name] = r
        return r
    OUT['missing'].append(name); return None

def V(name): return (OUT['params'].get(name) or {}).get('value')

I = re.I
n_ = lambda m: num(m.group(1).lower())
# --- Art. 39 composition / meetings / convening
grab('ar_seats_39', 39, r'a\) ' + r'(\d+) membros eleitos em lista por sufrágio ([^;\n]+)', 1,
     lambda m: {'seats': int(m.group(1)), 'suffrage': [s.strip() for s in re.split(r',| e ', m.group(2))]})
grab('ar_ordinary_venue_39_3', 39, r'têm lugar, rotativamente, nas sedes regionais da Ordem no continente', 3, lambda m: 'rotation_continental_regional_seats')
grab('ar_venue_exception_39_3', 39, r'podendo, porém, por proposta do bastonário e decisão do presidente da mesa, realizar-se noutros locais do território nacional', 3, lambda m: 'joint_condition:proposal_AND_decision')
grab('ar_convene_fraction_39_6b', 39, r'de ' + NUM + r' (terço|quarto|quinto|décimo) dos membros que a constituem', 6,
     lambda m: {'num': n_(m), 'den': FR[m.group(2)]}, I)
# --- Art. 72
grab('ar_seats_72_4', 72, r'Dos (\d+) membros a eleger para a assembleia de representantes', 4, lambda m: int(m.group(1)))
grab('ar_method_72_4', 72, r'de modo proporcional pelo método de (Hondt|[A-Z]\w+)', 4, lambda m: m.group(1))
grab('ar_prop_basis_72_4', 72, r'ao número de membros de cada especialidade e proveniência territorial', 4, lambda m: ['especialidade', 'proveniência territorial'])
grab('ar_all_specialties_72_4', 72, r'no entanto, de apresentar candidatos de todas as especialidades estruturadas na Ordem', 4, lambda m: 'list_must_include_every_specialty')
grab('ar_territorial_72_4', 72, r'a origem territorial dos membros obedece também ao mesmo sistema de representação e método, consoante o número de membros inscritos em cada região', 4, lambda m: 'dhondt_by_registered_members_per_region')
grab('ar_min_islands_72_5', 72, r'pelo menos, ' + NUM + r' candidatos? oriundos? de cada uma das regiões dos (\w+) e da (\w+)', 5,
     lambda m: {'min_each': n_(m), 'regions': [m.group(2), m.group(3)], 'cmp': '>='}, I)
grab('ar_min_delegation_72_5', 72, r'e ' + NUM + r' candidatos? de cada delegação distrital e insular', 5,
     lambda m: {'min_each': n_(m), 'cmp': '>=', 'unit': 'delegação distrital e insular'}, I)
grab('ar_island_equal_72_5', 72, r'sendo o número de candidatos totais de cada uma destas regiões igual', 5, lambda m: {'cmp': '==', 'join': 'Açores_total == Madeira_total (plain reading)'})
grab('ar_72_5_without_prejudice', 72, r'Sem prejuízo do disposto no número anterior', 5, lambda m: 'cumulative_with_72_4')
grab('trio_72_1', 72, r'A eleição do bastonário e dos ' + NUM + r' vice-presidentes', 1, lambda m: {'size': 1 + n_(m)}, I)
grab('trio_list_72_1', 72, r'é feita conjuntamente, em lista fechada', 1, lambda m: 'closed_joint_list')
grab('trio_diversity_72_1', 72, r'não podendo ser todos da mesma região, da mesma especialidade ou do mesmo sexo', 1,
     lambda m: {'not_all_same': ['região', 'especialidade', 'sexo'], 'join': 'each separately'})
grab('suplentes_trio_72_11', 72, r'Nas candidaturas aos órgãos bastonário e vice-presidentes não são permitidas candidaturas de membros suplentes', 11, lambda m: 0)
grab('suplentes_other_72_11', 72, r'não podem ultrapassar ' + NUM + r' (terço|quarto|quinto|décimo) dos membros elegíveis', 11,
     lambda m: {'num': n_(m), 'den': FR[m.group(2)], 'cmp': '<='}, I)
grab('suplentes_ar_72_11', 72, r'à exceção da assembleia de representantes, que não pode ultrapassar ' + NUM + r' (terço|quarto|quinto|décimo)', 11,
     lambda m: {'num': n_(m), 'den': FR[m.group(2)], 'cmp': '<='}, I)
# --- Art. 69.4 gender
grab('gender_min_69_4', 69, r'a proporção de pessoas de cada sexo não seja inferior a (\d+(?:,\d+)?) ?%', 4,
     lambda m: {'pct': float(m.group(1).replace(',', '.')), 'cmp': '>=', 'per': 'list'})
grab('gender_exc_pool_69_4', 69, r'salvo se no universo eleitoral existir uma percentagem de pessoas do sexo menos representado inferior a (\d+(?:,\d+)?) ?%', 4,
     lambda m: {'pct': float(m.group(1).replace(',', '.')), 'cmp': '<', 'effect': 'exception'})
grab('gender_exc_inapplicable_69_4', 69, r'ou tal seja manifestamente inaplicável', 4, lambda m: {'effect': 'exception', 'join': 'OR'})
grab('gender_scope_69_4', 69, r'As listas de candidatos aos órgãos eletivos da Ordem', 4, lambda m: 'all_elective_organs')
grab('extraordinary_69_3', 69, r'quando haja perda de quórum do mesmo, nos termos do n\.º (\d+) do artigo (\d+)\.º', 3,
     lambda m: {'ref_n': int(m.group(1)), 'ref_art': int(m.group(2))})
# --- Arts 33 / 34 territory
def regions33():
    p = art(33)
    if p is None: OUT['missing'].append('regions_33'); return
    t = p['text']; lo, hi = item(t, 1) or (0, len(t))
    regs = [{'region': m.group(1), 'seat': m.group(2), 'quote': m.group(0), 'byte_span': [boff(t, m.start()), boff(t, m.end())],
             'quote_sha256': h(m.group(0))}
            for m in re.finditer(r'(?m)^[a-z]\) A região (\w+), com sede (?:n[oa]s?|em) ([^;.\n]+)', t) if lo <= m.start() < hi]
    OUT['params']['regions_33_1'] = {'art': 33, 'n': 1, 'prov_id': p.get('prov_id'), 'text_sha256': h(t), 'value': regs, 'count': len(regs)}
    lo, hi = item(t, 2) or (0, 0); dist = {}
    for m in re.finditer(r'(?m)^[a-z]\) Região (\w+)(?:: ([^;.\n]+))?[;.]', t):
        if lo <= m.start() < hi:
            names = [x.strip() for x in re.split(r',| e ', m.group(2))] if m.group(2) else []
            dist[m.group(1)] = {'districts': names, 'n': len(names), 'quote': m.group(0),
                                'byte_span': [boff(t, m.start()), boff(t, m.end())], 'quote_sha256': h(m.group(0))}
    OUT['params']['districts_33_2'] = {'art': 33, 'n': 2, 'prov_id': p.get('prov_id'), 'text_sha256': h(t), 'value': dist,
                                       'total_mainland_districts': sum(v['n'] for v in dist.values())}
regions33()
grab('madeira_no_local_34_2', 34, r'No território da Região Autónoma da Madeira, as estruturas locais não se aplicam', 2, lambda m: {'madeira_local_units': 0})
grab('azores_local_islands_34_3', 34, r'No território da Região Autónoma dos Açores, as estruturas locais correspondem a ilhas', 3, lambda m: {'azores_local_unit': 'ilha', 'count_in_record': None})
# --- vacancies / terms
grab('ar_vacancy_67_1', 67, r'com exceção da assembleia de representantes e do conselho de admissão e qualificação, em que preenche o lugar o membro subsequente mais votado no último ato eleitoral', 1, lambda m: 'next_most_voted_not_suplente')
grab('quorum_loss_67_5', 67, r'o órgão é eleito nos (\w+) meses seguintes à verificação da perda de quórum', 5, lambda m: {'months': num(m.group(1))})
grab('by_election_window_67_8', 67, r'for superior a (\d+) dias', 8, lambda m: {'days': int(m.group(1)), 'cmp': '>'})
grab('short_term_68_1', 68, r'que não ultrapassem (\d+) meses', 1, lambda m: {'months': int(m.group(1)), 'cmp': '<='})
grab('eligibility_59_3_senior', 59, r'os membros efetivos com, pelo menos, (\w+) anos de exercício da profissão de engenheiro e', 3, lambda m: {'years': num(m.group(1)), 'cmp': '>='})
grab('eligibility_59_3_exec', 59, r'competências executivas, os membros efetivos com, pelo menos, (\w+) anos', 3, lambda m: {'years': num(m.group(1)), 'cmp': '>='})
grab('entry_into_force_8', 8, r'entra em vigor no (\w+) dia do (\w+) mês posterior à sua publicação', None,
     lambda m: {'day_ord': ORD.get(m.group(1)), 'month_ord': ORD.get(m.group(2))})
grab('ar_regs_by_ar', 129, r'regulamento de funcionamento da assembleia de representantes', None, lambda m: True)

# --- derived arithmetic (from parsed values only)
Dv = OUT['derived']
seats = (V('ar_seats_39') or {}).get('seats'); s72 = V('ar_seats_72_4')
Dv['ar_seats_consistent_39_72'] = {'art39': seats, 'art72': s72, 'equal': seats == s72 if seats and s72 else None}
g = V('gender_min_69_4')
def min_each(n, pct): return math.ceil(n * pct / 100 - 1e-9)
if g and seats:
    me = min_each(seats, g['pct'])
    Dv['ar_gender_min_each_sex'] = {'list_size': seats, 'pct': g['pct'], 'min_each': me,
                                    'feasible': 2 * me <= seats, 'note': 'ceil(size*pct/100), effective members only'}
tr = V('trio_72_1')
if g and tr:
    me = min_each(tr['size'], g['pct'])
    Dv['trio_gender_min_each_sex'] = {'list_size': tr['size'], 'pct': g['pct'], 'min_each': me,
        'feasible_strict': 2 * me <= tr['size'],
        'best_achievable_min_share_pct': round(100 * (tr['size'] // 2) / tr['size'], 2),
        'note': 'two sexes; strict ceil reading infeasible if feasible_strict is false; 72.1 alone only bars all-same-sex'}
sa = V('suplentes_ar_72_11'); so = V('suplentes_other_72_11')
if sa and seats:
    Dv['ar_suplentes_cap'] = {'max': seats * sa['num'] // sa['den'], 'exact': seats * sa['num'] / sa['den'],
                              'cmp': '<=', 'base': 'membros elegíveis (read as seats)'}
    if g:
        tot = seats + seats * sa['num'] // sa['den']
        Dv['ar_gender_if_suplentes_counted'] = {'list_size': tot, 'min_each': min_each(tot, g['pct'])}
if so: Dv['other_suplentes_fraction'] = so
cv = V('ar_convene_fraction_39_6b')
if cv and seats: Dv['ar_convene_members_min'] = {'min': math.ceil(seats * cv['num'] / cv['den']), 'of': seats}
d33 = (OUT['params'].get('districts_33_2') or {}).get('value') or {}
mi = V('ar_min_islands_72_5'); md = V('ar_min_delegation_72_5')
if seats and md:
    mainland = sum(v['n'] for v in d33.values())
    isl = mi['min_each'] if mi else 0
    floor_ = mainland * md['min_each'] + 2 * isl
    Dv['ar_territorial_floor'] = {'mainland_district_delegations': mainland,
        'per_delegation_min': md['min_each'], 'per_autonomous_region_min': isl,
        'azores_island_delegations': 'unknown (count not in record; 34.3 says local structures = islands)',
        'min_candidates_excl_azores_islands': floor_, 'seats': seats, 'fits': floor_ <= seats,
        'equality_join': 'Açores_total == Madeira_total (72.5 last clause)',
        'tension': 'Madeira has no local structures (34.2); Açores >= its island delegations, so Madeira total must be raised to the Açores total; both independent of the d\'Hondt share by registered members (72.4)'}
e = V('entry_into_force_8')
mt = re.search(r'de (\d{1,2}) de (\w+)', PP[0]['text']) if PP else None
yr = re.search(r'/(\d{4})', D.get('title') or '')
if e and mt and yr and e['month_ord'] and MES.get(mt.group(2)):
    y, mo = int(yr.group(1)), MES[mt.group(2)] + e['month_ord']
    y += (mo - 1) // 12; mo = (mo - 1) % 12 + 1
    dt = datetime.date(y, mo, e['day_ord'] or 1).isoformat()
    Dv['entry_into_force'] = {'publication': '%s-%02d-%02d' % (yr.group(1), MES[mt.group(2)], int(mt.group(1))),
                              'computed': dt, 'meta_in_force_from': D.get('in_force_from'),
                              'meta_matches': dt == D.get('in_force_from'),
                              'note': 'publication date read from title line "de D de mês" (Diário da República date presumed equal)'}
json.dump(OUT, sys.stdout, ensure_ascii=False, indent=1)
print()
