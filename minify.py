"""Run before viva: python minify.py"""
import re, os, glob

def min_css(t):
    t = re.sub(r'/\*.*?\*/', '', t, flags=re.DOTALL)
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'\s*([{}:;,>+~])\s*', r'\1', t)
    return re.sub(r';\}', '}', t).strip()

def min_js(t):
    t = re.sub(r'//[^\n]*', '', t)
    t = re.sub(r'/\*.*?\*/', '', t, flags=re.DOTALL)
    return re.sub(r'\s+', ' ', t).strip()

def min_html(t):
    t = re.sub(r'<!--(?!\[).*?-->', '', t, flags=re.DOTALL)
    return re.sub(r'\s+', ' ', t).strip()

for src,dst,fn in [('static/css/style.css','static/css/style.min.css',min_css),
                   ('static/js/main.js','static/js/main.min.js',min_js)]:
    if os.path.exists(src):
        with open(src) as f: t=f.read()
        with open(dst,'w') as f: f.write(fn(t))
        os.remove(src); print(f'{src} → {dst}  (source deleted)')

for path in glob.glob('templates/*.html'):
    with open(path) as f: t=f.read()
    with open(path,'w') as f: f.write(min_html(t))
    print(f'HTML: {path}')
print('Done.')
