import os;os.chdir('/input');f,=os.listdir();l=[*open(f)];o='';i=1
while l[i:]:
 r,c=map(int,l[i].split());i+=1;w=c+1;g=''.join(l[i:i+r])+'#'*c;i+=r;e=g.index('E');v=q={g.index('S')};a=0
 while q and e not in q:q={x+d for x in q for d in(1,-1,w,-w)if g[x+d]>'#'}-v;v|=q;a+=1
 o+=f"{a*(e in q)or-1}\n"
open('/output/'+f[:-2]+'out','w').write(o)
