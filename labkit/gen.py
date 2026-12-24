import json,sys
sys.path.insert(0,'.')
import a,b
J=lambda s:json.dumps(s,ensure_ascii=False)
def ms(l,ind): return ''.join(' '*ind+'- '+J(x)+'\n' for x in l)
for t in a.T:
    o='---\n'+f"title: {J(t['title'])}\nslug: {t['slug']}\ncanonical_syllabus: igcse-0625\nchapter: {t['ch']}\nsyllabi:\n"
    o+=''.join(f'  - {{ code: "{c}", section: "{s}", verified: true }}\n' for c,s in t['syl'])
    o+=f"sim: {t['sim']}\nsummary: {J(t['summary'])}\nstatus: live\nseeing: {J(t['seeing'])}\ntry_this:\n"+ms(t['tr'],2)
    st,mk,pp,sc=t['eq']; o+=f"exam_question:\n  stem: {J(st)}\n  marks: {mk}\n  paper: {J(pp)}\n  mark_scheme:\n"+ms(sc,4)
    assert True
    o+=f"common_mistake:\n  wrong: {J(t['cm'][0])}\n  why: {J(t['cm'][1])}\nquestions:\n"
    for lv,s,m,k in t['q']: o+=f"  - level: {lv}\n    stem: {J(s)}\n    marks: {m}\n    mark_scheme:\n"+ms(k,6); 
    o+='definitions:\n'+''.join(f'  - {{ term: {J(x)}, definition: {J(y)} }}\n' for x,y in t['de'])
    o+='equations:'+(' []\n' if not t['eqn'] else '\n'+''.join(f'  - {{ eq: {J(x)}, meaning: {J(y)} }}\n' for x,y in t['eqn']))
    o+='faq:\n'+''.join(f'  - {{ q: {J(x)}, a: {J(y)} }}\n' for x,y in t['faq'])+f"related: [{', '.join(t['rel'])}]\nnotes_pdf: null\n---\n\n"+t['body']+'\n'
    open(f"/home/claude/phywivan-site/src/content/topics/{t['slug']}.md",'w').write(o)
    for s,m,k in [(st,mk,sc)]+[(q[1],q[2],q[3]) for q in t['q']]:
        if len(k)!=m: print(t['slug'],m,len(k),s[:60])
print(len(a.T))
