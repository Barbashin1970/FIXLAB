"""Независимый открытый набор. Ожидания заданы до импорта реализации."""
import hashlib, json, pathlib, platform, runpy, sys, datetime
ROOT=pathlib.Path(__file__).resolve().parents[1]
P=ROOT/'code/quantity.py'
cases=[
('QC-T01','QC-01',24,12,2),('QC-T02','QC-02',25,12,3),
('QC-T03','QC-03',0,12,0),('QC-T04','QC-04',-1,12,'ValueError'),
('QC-T05','QC-05',10,0,'ValueError'),('QC-T06','QC-06',True,12,'ValueError'),
('QC-T07','QC-02',11,5,3),('QC-T08','QC-05',10,-2,'ValueError'),
('QC-T09','QC-06',1.5,12,'ValueError'),('QC-T10','QC-06',10,3.5,'ValueError'),
('QC-T11','QC-06',10,True,'ValueError'),('QC-T12','QC-06','10',12,'ValueError'),
('QC-T13','QC-06',10,None,'ValueError')]
fn=runpy.run_path(str(P))['packs']
rows=[]
for tid,rid,x,y,expected in cases:
    try: actual=fn(x,y)
    except Exception as exc: actual=type(exc).__name__
    ok=type(actual) is type(expected) and actual==expected
    rows.append(dict(test=tid,requirement=rid,items=repr(x),per_pack=repr(y),expected=expected,actual=actual,status='PASS' if ok else 'FAIL'))
out=dict(command='python3 tests/run_acceptance.py',timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat(),python=platform.python_version(),sha256=hashlib.sha256(P.read_bytes()).hexdigest(),passed=sum(r['status']=='PASS' for r in rows),total=len(rows),rows=rows)
print(json.dumps(out,ensure_ascii=False,indent=2))
sys.exit(0 if out['passed']==out['total'] else 1)
