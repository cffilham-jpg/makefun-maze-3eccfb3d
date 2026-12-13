import os
os.chdir('/input');n,=os.listdir();a=[*open(n)];k=1;o=''
while a[k:]:
 r,c=map(int,a[k].split());k+=1;c+=1;g=''.join(a[k:k+r])+'#'*c;k+=r
 f=v={g.index('S')};e=g.index('E');d=0
 while f and e not in f:f={j for i in f for j in(i-1,i+1,i-c,i+c)if g[j]>'#'}-v;v|=f;d+=1
 o+=str(d*(e in f)or-1)+'\n'
open('/output/'+n[:-2]+'out','w').write(o)
