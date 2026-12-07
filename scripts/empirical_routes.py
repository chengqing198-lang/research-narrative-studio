"""Read the installed corpus card index and match routes to locked evidence."""
from collections import Counter
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json
from math import log
from pathlib import Path
import re

LIBRARY=Path(__file__).resolve().parents[1]/'references/disciplines'
ALIASES={
'EcoEnv':['EcoEnv'],'EcoEnvEarth_Ecology':['EcoEnv'],'EcoEnvEarth':['EcoEnv','EarthHydro'],
'EarthHydro':['EarthHydro'],'EarthHydroGIS':['EarthHydro'],'EconPolicy':['EconPolicy'],
'EconCausalPolicy':['EconPolicy'],'BioMed':['BioMed'],'BioMedClinical':['BioMed'],
'PhysEng':['PhysEng'],'PhysEngSystems':['PhysEng'],'CompAI':['CompAI'],'CompAIVis':['CompAI'],
'BroadFlagship':[],'SciSciMeta':[]}
FAMILIES=['EcoEnv','EarthHydro','EconPolicy','BioMed','PhysEng','CompAI']
STOP=set('the these those their when where what for from this that they each with which first then results data study method used using within between under across should could single same paper evidence route choose check name score use more than have also into only such how and are not was were can may has had all any one two our its per via out but who why yet nor non new set run see both most some many much over after before while during through about other based given must whose plus tell existing will would been being does did done make made just like very well even still here there'.split())
ZH={'校准':'calibration','空间':'spatial','流域':'catchment','基线':'baseline','抽样':'sampling','不确定':'uncertainty','政策':'policy','回归':'regression','访谈':'interviews','队列':'cohort','预测':'prediction','传感器':'sensor','模拟':'simulation','估值':'valuation','成本':'cost','生物多样性':'biodiversity','占域':'occupancy','随访':'follow-up','问卷':'questionnaire','验证':'validation','降水':'rainfall','时间序列':'time series','暴露':'exposure'}
def flatten(obj):
    if isinstance(obj,str):return obj
    if isinstance(obj,dict):return ' '.join(flatten(v) for k,v in obj.items() if k not in ('source_file','identifier_or_doi','exact_value'))
    if isinstance(obj,list):return ' '.join(map(flatten,obj))
    return ''
def language(text):
    return text.lower()+' '+' '.join(v for k,v in ZH.items() if k in text)
def tokens(text):
    return {w for w in re.findall(r'[a-z][a-z-]{2,}',language(text)) if w not in STOP}
def scope(ledger):
    values=[ledger['primary_discipline'],*ledger['secondary_disciplines']]
    return list(dict.fromkeys(d for v in values for d in ALIASES[v])) or FAMILIES.copy()
def indexes(ledger):
    return {d:json.loads((LIBRARY/d/'routes.json').read_bytes()) for d in scope(ledger)}
def ledger_fields(ledger):
    fields={'sample_scope':flatten(ledger['sample_scope'])}
    for section,ident in [('verified_facts','fact_id'),('null_or_boundary_results','boundary_id'),('closest_prior_art','prior_id'),('main_exhibits','exhibit_id')]:
        for row in ledger[section]:fields[section+'/'+row[ident]]=flatten(row)
    return fields
def pattern_matches(index,text):
    return {k for k,pattern in index['move_patterns'].items() if re.search(r'\b(?:'+pattern+r')\b',language(text),re.I)}
def triggered(index,evidence):
    seen=pattern_matches(index,evidence)
    return [p for p in index['anti_patterns'] if set(p['moves'])<=seen]
def recommendation(ledger,k=4):
    if type(k)!=int or k<1:raise ValueError('top-k must be a positive integer')
    families=indexes(ledger);fields=ledger_fields(ledger)
    asserted=' '.join(t for key,t in fields.items() if key.startswith(('verified_facts/','main_exhibits/')))
    candidates=[]
    field_tokens={key:tokens(t) for key,t in fields.items()}
    for d,index in families.items():
        field_moves={key:pattern_matches(index,t) for key,t in fields.items()}
        flags=triggered(index,asserted)
        for c in index['cards']:
            vocabulary=tokens(' '.join([c['title'],*c['terms'],*(k.replace('_',' ') for k in c['moves'])]))
            signals=[];score=0.
            for key,words in field_tokens.items():
                lexical=words & vocabulary
                structural=field_moves[key] & set(c['moves'])
                if not lexical and not structural:continue
                weight=2.5 if key.startswith('verified_facts/') else 1.7 if key.startswith('main_exhibits/') else .5
                score+=weight*(len(structural)*2+min(3,len(lexical)))
                signals.append(dict(field=key,terms=sorted(lexical),moves=sorted(structural)))
            if d in ALIASES[ledger['primary_discipline']]:score+=1
            candidates.append((score,c,signals,flags,d))
    chosen=[];parents=set();archetypes=set();seen_moves=set()
    while candidates and len(chosen)<k:
        def rank(item):
            score,c,*_=item
            # Prefer a distinct parent among evidence-matched candidates, then new mechanisms.
            return (score>1,c['parent_id'] not in parents,score-3*(c['archetype_id'] in archetypes)-2*len(set(c['moves'])&seen_moves),c['sub_pattern_id'])
        item=max(candidates,key=rank);candidates.remove(item)
        score,c,sig,flags,d=item
        parents.add(c['parent_id']);archetypes.add(c['archetype_id']);seen_moves.update(c['moves'])
        entry={key:deepcopy(c[key]) for key in ['sub_pattern_id','archetype_id','parent_id','title','corpus_support','selection_basis','five_step_writing_route','empirical_referee_risks']}
        entry['selection_basis']['matched_ledger_signals']=sig
        entry.update(discipline=d,match_score=score,anti_patterns=flags,winner_selection='DEFERRED_TO_HUMAN')
        chosen.append(entry)
    return dict(ledger_sha256=ledger['ledger_sha256'],recommendations=chosen,winner_selection='DEFERRED_TO_HUMAN')
def require(ok,msg):
    if not ok:raise ValueError(msg)
def enriched(o,ledger):
    obj=deepcopy(o);cid=o.get('sub_pattern_id')
    if 'sub_pattern_id' in o:
        require(isinstance(cid,str) and cid.strip(),'Expected a sub_pattern_id')
        found=[(c,i) for i in indexes(ledger).values() for c in i['cards'] if c['sub_pattern_id']==cid]
        require(len(found)==1,'Unknown or out-of-discipline sub_pattern_id: '+cid)
        c,index=found[0]
        require(o['archetype_id']==c['archetype_id'],'Archetype differs from the selected tactical card')
        obj.setdefault('selection_basis',dict(why_pick_this_route=c['selection_basis']['when_to_pick'],tradeoff_vs_other_options=c['selection_basis']['differentiation_vs_siblings']))
        obj.setdefault('writing_route_5steps',c['five_step_writing_route'])
        obj.setdefault('corpus_referee_risks',c['empirical_referee_risks'])
        direct=flatten([o.get('core_claim_en'),o.get('hook_admission_evidence'),o.get('empirical_defense'),o.get('figure_claim_map')])
        facts=flatten([r for r in ledger['verified_facts'] if r['fact_id'] in o.get('cited_fact_ids',[])])
        obj['empirical_anti_patterns']=triggered(index,facts+' '+direct)
        obj['corpus_support']=c['corpus_support']
    if 'selection_basis' in obj:
        v=obj['selection_basis']
        require(isinstance(v,dict) and all(isinstance(v.get(k),str) and v[k].strip() for k in ('why_pick_this_route','tradeoff_vs_other_options')),'Invalid option selection_basis')
    if 'writing_route_5steps' in obj:
        v=obj['writing_route_5steps']
        require(isinstance(v,list) and len(v)==5 and all(isinstance(s,str) and s.strip() for s in v),'Expected five nonempty writing steps')
    if 'corpus_referee_risks' in obj:
        v=obj['corpus_referee_risks']
        require(isinstance(v,list) and all((isinstance(s,str) and s.strip()) or (isinstance(s,dict) and all(isinstance(s.get(k),str) and s[k].strip() for k in ('attack','defense'))) for s in v),'Invalid corpus referee risk')
    return obj
def render(o):
    out=[]
    if o.get('sub_pattern_id'):out.append('**Tactical route** · '+o['sub_pattern_id'])
    if 'selection_basis' in o:
        s=o['selection_basis'];out+=['#### 选择依据与同组取舍',s['why_pick_this_route'],s['tradeoff_vs_other_options']]
    if 'writing_route_5steps' in o:out+=['#### 五步写作与证据推进路线','\n'.join(f'{i}. {s}' for i,s in enumerate(o['writing_route_5steps'],1))]
    if 'corpus_referee_risks' in o or o.get('empirical_anti_patterns'):
        out.append('#### 审稿语料蒸馏风险与防御')
        for s in o.get('corpus_referee_risks',[]):
            out.append(s if isinstance(s,str) else f"{s['attack']} {s['defense']}")
        for p in o.get('empirical_anti_patterns',[]):
            out.append(f"{p['id']} · Δp {p['delta_p_pp']:.2f} pp ({p['n_pos']} positive, {p['n_neg']} deficient). {p['required_mitigation']}")
    return out

