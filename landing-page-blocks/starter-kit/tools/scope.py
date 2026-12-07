import re
def _split_top(css):
    out=[];i=0;n=len(css)
    while i<n:
        j=css.find('{',i)
        if j<0:break
        sel=css[i:j].strip();d=1;k=j+1
        while d and k<n:
            if css[k]=='{':d+=1
            elif css[k]=='}':d-=1
            k+=1
        out.append((sel,css[j+1:k-1]));i=k
    return out
def scope(css,root):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    res=[]
    for sel,body in _split_top(css):
        if sel.startswith('@media') or sel.startswith('@supports') or sel.startswith('@container'):
            res.append(sel+'{'+scope(body,root)+'}')
        elif sel.startswith('@keyframes'):
            res.append(sel+'{'+body.strip()+'}')
        else:
            parts=[]
            for s in sel.split(','):
                s=s.strip()
                if s.startswith('&'):parts.append(root+s[1:])
                else:parts.append(root+' '+s)
            res.append(','.join(parts)+'{'+' '.join(body.split())+'}')
    return '\n'.join(res)
