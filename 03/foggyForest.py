import sys, re, os

def partOne(inpu) :
    with open(inpu,"r") as inp :
#        gr=[]
        posd=[]
        x=0
        for i in inp :
            y=0
            if "#" in i : 
                for j in i[:-1] :
                    if j=="#" :
                        posd.append((x,y))
                    y+=1
            x+=1
        maxx=x-1
        maxy=len(i[:-1])-1
    nsquare=0
    posd = set(posd)    # juste avant les boucles de comptage
    for p in posd :
        toc=[(p[0],k) for k in range(p[1] + 1, maxy + 1)]
        for t in toc :
            if t in posd :
                if (p[0]+t[1]-p[1],p[1]) in posd :
                    if (p[0]+t[1]-p[1],t[1]) in posd:
                        nsquare+=1
    return nsquare

print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,"r") as inp :
        posd=[]
        x=0
        for i in inp :
            y=0
            if "#" in i : 
                for j in i[:-1] :
                    if j=="#" :
                        posd.append((x,y))
                    y+=1
            x+=1
        maxx=x-1
        maxy=len(i[:-1])-1
    d=[]
    nsquare=0
    posd = set(posd)    # juste avant les boucles de comptage
    for p in posd :
        d=[x for x in posd if x[1]>p[1] and x[0]>=p[0]]
        for t in d :
            xd=t[0]-p[0]
            yd=t[1]-p[1]
            if (t[0]+yd,t[1]-xd) in posd:
                if (p[0]+yd,p[1]-xd) in posd:
                    nsquare+=1
    return nsquare


print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


