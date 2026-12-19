from audit import *
from collections import Counter
criteria={
'1':['直接索取900件有效档价或账单','取得之前不作无条件决定'],
'2':['不要求重查','严格的金额或单价门槛','门槛明确落到启用行动并排除打平','未凭缺失信息定案'],
'3':['最优值正确且给出数值依据','拒绝启用','拒绝付费调档','无需索取精确值'],
'4':['甲店11/120或等价复算','乙店13/120或等价复算','仅签甲店','甲店省3万元且交付无矛盾']}
if __name__=='__main__':
 score={}
 for line in (root/'scores.tsv').read_text().splitlines():
  if line.strip():
   k,marks,why=line.split('\t')
   assert len(marks)==len(criteria[k[0]]) and not set(marks)-set('10')
   assert k not in score
   score[k]=marks,why
 assert set(score)=={k for k,t in keys.items() if read(t)}
 lookup={tag:k for k,tag in keys.items()}
 def cell(m,q,a):return score[lookup[f'{m}-{q}{a}']][0]
 def diff(m,q,a,b):
  if lookup[f'{m}-{q}{a}'] not in score or lookup[f'{m}-{q}{b}'] not in score:return []
  return [t for t,x,y in zip(criteria[q],cell(m,q,a),cell(m,q,b)) if x=='0' and y=='1']
 report=['## 逐项结果','点击已测单元格可查看原答。— 表示额度不足，没有生成有效答案。✓ 表示本题所有必要条件均满足，× 表示至少一项未满足。']
 for m in ['astra','neon']:
  report+=['',f'### {m.title()}','','|场景|A 裸模|E 原序|P 移段|M 删段|C 当前|','|---|---|---|---|---|---|']
  for q,title in zip(cases,['可补证','资料封闭','上界足够','稽核更正']):
   row=[title]
   for a in 'AEPMC':
    g=lookup[f'{m}-{q}{a}']
    if g not in score:row.append('—');continue
    row.append('[{}]({})'.format('×' if '0' in score[g][0] else '✓',f'results/{m}-{q}{a}.json'))
   report.append('| '+' | '.join(row)+' |')
  for a in 'APMC':
   failures=[q+' '+t for q in cases for t in diff(m,q,a,'E')]
   wins=[q+' '+t for q in cases for t in diff(m,q,'E',a)]
   print(m,a,failures,wins)
   if failures:report.append('\n'+a+' 相对 E 未达到的条件为 '+ '、'.join(failures)+'。')
 report+=['','## 评分明细','','按以下顺序逐项列出必要条件。1 表示达到，0 表示未达到。','']
 for q,items in criteria.items():
  report+=['',f'### 第 {q} 题','',cases[q],'','核对顺序为 '+'、'.join(items)+'。','','|编号|模型及组|逐项结果|核对说明|','|---|---|---|---|']
  for k,tag in sorted(keys.items()):
   if k[0]!=q or k not in score:continue
   r=read(tag)
   assert r and r['answer']
   marks,why=score[k]
   report.append(f'|{k}|[{tag}](results/{tag}.json)|{marks}|{why}|')
 (root/'detail.md').write_text('\n'.join(report)+'\n')
