from random import Random

def panel(k):
    r=Random(731029+487*k)
    probes=[]
    for q in range(28):
        a=q%7+1
        b=r.randrange(4) if q>=7 else 0
        blind=r.randrange(4)
        error=r.randint(5,18)
        probes.append((a,b,blind,error))
    rows=[]
    for label in range(8):
        for group in range(4):
            for rep in range(20):
                phase=r.randrange(4)
                bits=[]
                for a,b,blind,error in probes:
                    bit=((a & label).bit_count()+(b & phase).bit_count())%2
                    flip=r.randrange(100)<error+28*(blind==group)
                    bits.append(bit^int(flip))
                rows.append((label,group,bits))
    return rows
