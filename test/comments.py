"""python3 -I test/comments.py : lists line comments that look as if they swallowed code (a // with statements after it on the same line)"""
import re,glob,os
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'); bad=0
for f in sorted(glob.glob(d+'/**/*.js',recursive=True)):
    if 'vendor' in f: continue
    for n,l in enumerate(open(f),1):
        m=re.search(r'(?<!:)//(.*)',l)
        if m and re.search(r'[\w\])]\s*(\+|-|\*)?=\s*[^=].*;|\w\([^)]*\);|\bvec[234]\b.*;',m.group(1)): bad+=1; print(os.path.basename(f),n,m.group(1).strip()[:160])
print('suspicious comments:',bad)
