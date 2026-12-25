import math
FX=0.976
def ship_client(w):
    g=w*1000
    for lim,p in [(200,7.99),(300,12.99),(600,14.99),(1200,22.99),(2000,29.99),(3000,39.99),(5000,59.99)]:
        if g<=lim+1e-6: return p
def ship_k(w): return (6 if w<=0.2+1e-9 else 11.5+13.5*w)*FX
def profit(P,C,w,d=0):
    t=P*(1-d)+ship_client(w); return round(t-t*21/121-(t*0.025+0.25)-C-ship_k(w),2)
def minprice(C,w,target=1.0,d=.15):
    p=1.0
    while profit(p,C,w,d)<target: p+=0.05
    r=math.floor(p)+0.95
    return round(r if r>=p-1e-9 else r+1,2)
