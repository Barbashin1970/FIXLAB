"""Открытый прогон ПМИ МС: эталоны хранятся отдельно в evidence/cases.csv."""
from pathlib import Path
import csv, json, sys, subprocess, importlib.util, hashlib, datetime, ast, math
root=Path(__file__).resolve().parents[1]
src=root/'code/weather.py'
with (root/'evidence/cases.csv').open(encoding='utf-8',newline='') as f:
    cases=list(csv.DictReader(f))
spec=importlib.util.spec_from_file_location('weather_ref',src)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
values={'0':0,'11.9':11.9,'12.0':12.0,'12.1':12.1,'-1':-1,'None':None,'"нет данных"':'нет данных','True':True,'NaN':float('nan'),'+inf':float('inf'),'-inf':float('-inf')}
results=[]
for case in cases:
    method=case['method']; inp=case['input']; expected=case['expected']; detail=''
    try:
        if method=='function':
            actual=mod.classify_wind(values[inp]); ok=actual==expected
        elif method in ('cli','isolated'):
            flags=['-I','-S'] if method=='isolated' else []
            p=subprocess.run([sys.executable,*flags,str(src)],input=inp+'\n',text=True,capture_output=True,timeout=10)
            detail=p.stdout.strip(); actual=detail.split('Сигнал: ')[-1].strip()
            ok=p.returncode==0 and actual==expected and 'Сигнал: '+expected in detail
            if (case['requirement']=='MS-04' or method=='isolated'):
                ok=ok and 'Температура (учебная): -15 °C' in detail and f'Ветер: {float(inp)} м/с' in detail
        else:
            tree=ast.parse(src.read_text(encoding='utf-8'))
            imports=[a.name for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names]
            calls={ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)}
            allowed={'type','math.isfinite','float','input','print','classify_wind','main'}
            ok=imports==['math'] and not any(isinstance(n,ast.ImportFrom) for n in ast.walk(tree)) and calls<=allowed
            actual='imports math; no network calls in reviewed source' if ok else str((imports,sorted(calls-allowed)))
            detail='Статический анализ импортов и вызовов для данного снимка; не сетевой мониторинг.'
        status='PASS' if ok else 'FAIL'
    except Exception as e:
        actual=type(e).__name__+': '+str(e); status='FAIL'
    results.append(dict(case,actual=actual,status=status,detail=detail))
report={'timestamp':datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'python':sys.version.split()[0],
        'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'cases_sha256':hashlib.sha256((root/'evidence/cases.csv').read_bytes()).hexdigest(),
        'planned':len(cases),'passed':sum(x['status']=='PASS' for x in results),'results':results}
print(json.dumps(report,ensure_ascii=False,indent=2))
sys.exit(0 if report['passed']==report['planned'] else 1)
