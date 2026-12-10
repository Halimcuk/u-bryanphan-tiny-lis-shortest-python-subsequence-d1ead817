from bisect import*
i=map(int,open(0).read().split())
for _ in[0]*next(i):
 d=[]
 for _ in[0]*next(i):
  j=bisect_left(d,x:=next(i));d[j:j+1]=x,
 print(len(d))
