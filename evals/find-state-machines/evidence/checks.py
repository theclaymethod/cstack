import sys, json
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'fixture'))
from library import Library
from history import History
from activation import Registration
from jobs import Job, Stage, EDGES
results = []
def snap(x):
    return {k: getattr(x,k) for k in ('selected','loading','data','error')}
def new():
    pending=[]
    obj=Library(lambda item,ok,fail: pending.append((item,ok,fail)))
    return obj,pending
x,p=new(); x.select('A'); x.select('B'); p[1][1]('B data'); p[0][1]('A data')
assert x.selected=='B' and x.data=='A data'
results.append({'check':'older success wins after newer success','actual':snap(x)})
x,p=new(); x.select('A'); x.clear(); p[0][1]('A data')
assert x.selected is None and x.data=='A data'
results.append({'check':'success after clear repopulates data','actual':snap(x)})
x,p=new(); x.select('A'); p[0][1]('A data'); x.select('B')
assert x.data=='A data' and x.selected=='B' and x.loading
results.append({'check':'previous data retained on new selection','actual':snap(x)})
x,p=new(); x.select('A'); x.select('B'); p[0][2]('A error')
assert x.selected=='B' and not x.loading and x.error=='A error'
results.append({'check':'old failure ends loading while new request pending','actual':snap(x)})
p[1][1]('B data')
assert x.error=='A error' and x.data=='B data'
results.append({'check':'success does not clear prior stale error','actual':snap(x)})
x,p=new(); x.select('A'); x.clear(); p[0][2]('A error')
assert x.selected is None and x.error=='A error'
results.append({'check':'failure after clear repopulates error','actual':snap(x)})
r=Registration(); assert r.verify(0) is False
assert r.invite(0) is True and r.sent_at==0
assert r.verify(0) is True and r.verified_at==0
assert r.invite(1) is False and r.verify(1) is False
r=Registration(); assert r.invite(0) and r.invite(1) and r.sent_at==1
results.append({'check':'registration zero ticks, verify-before-invite, repeated invite, terminal guards','result':'passed'})
s=set(); h=History(s); h2=History(s)
assert not h.watched('u','v'); h.mark('u','v'); h.mark('u','v')
assert h2.watched('u','v') and not h2.watched('other','v')
h2.unmark('u','v'); h.unmark('u','v'); assert not h.watched('u','v')
results.append({'check':'history shared store, pair isolation, idempotent mark/unmark','result':'passed with in-memory set, not external durability'})
# Reach each stage through legal public actions rather than assigning state.
paths={Stage.QUEUED:[],Stage.RUNNING:['start'],Stage.DONE:['start','complete'],Stage.FAILED:['start','fail']}
count=0
for stage,path in paths.items():
    for event in ['start','complete','fail','retry','unknown']:
        j=Job()
        for step in path: j.act(step)
        before=j.stage
        if (stage,event) in EDGES:
            j.act(event); assert j.stage==EDGES[stage,event]
        else:
            try: j.act(event)
            except KeyError: pass
            else: raise AssertionError('invalid event accepted')
            assert j.stage==before
        count+=1
results.append({'check':'job transition matrix, valid transitions and rejected writes','cases':count,'result':'passed'})
print(json.dumps(results,indent=2))
