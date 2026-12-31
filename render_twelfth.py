from pathlib import Path
import re,html,subprocess,csv
P=Path
md=P("TwelfthReview.md").read_text()
body=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--section-divs','--wrap=none'],input=md.encode()).decode()
head='9924a353b78b2920c20fdf585ae0e302d6206451'
base='https://github.com/constantterm/gln/blob/'+head+'/'
for path in re.findall(re.escape(base)+r'([^#"]+)',body):
 assert (P('../gln')/path).is_file(),path
import json
def record(x):
 return [int(x[k]) for k in ('size','missing','h','excess','d','terms','rectangle')]
db=[record(x) for x in csv.DictReader(open('logs/twelve/certificates.csv'))]
panel=P("explorer12.html").read_text().replace("RECORDS12",json.dumps(db,separators=(',',':')))
body=body.replace('<p>The companion HTML includes an interactive pattern explorer.</p>',panel)
assert 'const records=' in body
rows=list(csv.reader(open('logs/headlines.csv')))[1:]
assert len(rows)==29 and all(r[4]=='True' for r in rows)
appendix='<section id="index"><h2>Index of all 29 headline comparisons</h2><p>Open either source at its pinned line. Expand a name to read its whitespace-normalized signature. All matched. The final column counts direct references to the local Langlands data predicate.</p><table><thead><tr><th>Theorem</th><th>Challenge</th><th>Solution</th><th>Guards</th></tr></thead><tbody>'
for name,c,p,s,ok,n,typ in rows:
 appendix+=f'<tr><td><details><summary>{html.escape(name[8:])}</summary><p>{html.escape(typ[:-2])}</p></details></td><td><a href="{base}Challenge.lean#L{c}">{c}</a></td><td><a href="{base}{p}#L{s}">{p[8:-5]} L{s}</a></td><td>{n}</td></tr>'
appendix+='</tbody></table></section>'
toc=''.join(f'<a href="#{i}">{re.sub("<[^>]+>","",n)}</a>' for i,n in re.findall(r'<section id="([^"]+)" class="level2">\s*<h2>(.*?)</h2>',body))
assert len(toc)>200
style="""
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f6f6f2;color:#182e39;font:16px/1.56 system-ui,sans-serif}header{background:#123740;border-top:6px solid #42c9aa;color:#e9fffa;padding:21px max(5vw,calc((100vw - 1220px)/2));font-size:12px;font-weight:700;letter-spacing:2px}main{max-width:1260px;margin:0 auto;display:grid;grid-template-columns:225px minmax(0,1fr);gap:35px;padding:25px}nav{position:sticky;top:15px;align-self:start;font-size:13px;line-height:1.4;padding-top:16px}nav a{display:block;padding:11px 4px;border-bottom:1px solid #dfe5df;text-decoration:none}nav b{font-size:11px;letter-spacing:1.6px}article{min-width:0;overflow-wrap:anywhere}article>section{background:white;padding:30px 42px 45px;border:1px solid #e1e6e1}section{scroll-margin-top:18px}h1,h2,h3{line-height:1.15;letter-spacing:-.025em}h1{font:600 39px/1.15 Georgia,serif;margin:10px 0}h1+p{font-size:14px;color:#556674}h2{margin-top:42px;font-size:25px;padding-top:18px;border-top:2px solid #138372}h3{font-size:20px;margin-top:26px}a{color:#06685f;text-underline-offset:3px}a:hover,summary:hover{color:#af4d22}li{margin:10px 0}table{width:100%;border-collapse:collapse;font-size:14px}th{text-align:left;background:#133941;color:#fff}td,th{vertical-align:top;padding:12px}td{border-bottom:1px solid #e1e7e7}tr:nth-child(even){background:#f2f7f6}td:first-child{width:23%;font-weight:600}#index td:first-child{width:55%}code{font-size:.9em;color:#164557;background:#eaf2f2;padding:1px 3px;white-space:pre-wrap}pre{background:#eaf2f2;padding:14px}summary{cursor:pointer;color:#096356}details p{font-size:13px;font-weight:400}#verdict>p:first-of-type{background:#e6f5ee;border-left:4px solid #14816d;padding:18px}#index{background:white;padding:5px 38px 24px}
@media(max-width:940px){main{display:block;padding:9px}nav{position:static;padding:12px 8px}nav a{display:inline-block;margin-right:12px;padding:5px}article>section,#index{padding:14px}h1{font-size:30px}td,th{padding:6px}table{font-size:13px}}
@media print{nav,header{display:none}body,main,article>section,#index{display:block;padding:0;background:white;border:none;font-size:10pt}h1{font-size:22pt}h2{font-size:16pt}h2,h3{break-after:avoid}tr{break-inside:avoid}th{color:#123940;background:#eee}table{font-size:9pt}#index{break-before:page}}
"""
P('GLN-twelfth-review.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GLN | Twelfth review at 9924a353b78b</title><style>'+style+'</style></head><body><header>COGSECSKILLS &nbsp; / &nbsp; FORMAL MATHEMATICS REVIEW</header><main><nav><b>CONTENTS</b>'+toc+'<a href="#index">All 29 statements</a></nav><article>'+body+appendix+'</article></main></body></html>')
print('Source links verified, comparison rows',len(rows),'report bytes',P('GLN-twelfth-review.html').stat().st_size)

