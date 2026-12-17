import json,re
src=''.join(open(f'src/q{i}.js').read() for i in range(1,5))
bank=[];u=None;un=None;errs=[]
for m in re.finditer(r"unit\((\d+),'([^']*)'\);|sec\('([^']*)',`(.*?)`\);",src,re.S):
    if m.group(1): u=int(m.group(1));un=m.group(2);continue
    s=m.group(3)
    for line in m.group(4).strip().split('\n'):
        p=line.strip().split('|')
        if len(p)!=6: errs.append(line);continue
        if len(set(p[1:5]))<4: errs.append('DUP '+line)
        bank.append({'u':u,'un':un,'s':s,'q':p[0],'a':p[1:5],'why':p[5]})
print(len(bank),'errors',errs)
js='const BANK='+json.dumps(bank,ensure_ascii=False,separators=(',',':'))+';'
t=open('src/template.html').read().replace('/*BANK*/',js)
open('index.html','w').write(t)
