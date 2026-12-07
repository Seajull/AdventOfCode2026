import sys, re, os
from itertools import combinations

def partOne(inpu) :
    with open(inpu,"r") as inp :
        barcode=[]
        for i in inp :
            barcode.append(i.strip())
    tot=0
    for b in barcode :
        ls=1
        while ls<=len(b) :
            chunk=[b[i:i+ls] for i in range(0,len(b),ls)]
            if len(set(chunk))==1 :
                tot+=len(chunk[0])
                break
            toc=sorted(list(set(chunk)),key=len, reverse=True)
            combi=list(combinations(toc,2))
            found=True
            for t in combi:
                for x,y in zip(t[0],t[1]) :
                    if x==y or y=="?" or x=="?" :
                        continue
                    found=False 
            if found :
                tot+=len(toc[0])
                break
            ls+=1
    return tot


print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,"r") as inp :
        barcode=[]
        for i in inp :
            barcode.append(i.strip())
    barcode=["".join(barcode)]
    tot=0
    for b in barcode :
        ls=1
        while ls<=len(b) :
            chunk=[b[i:i+ls] for i in range(0,len(b),ls)]
            if len(set(chunk))==1 :
                tot+=len(chunk[0])
                break
            toc=sorted(list(set(chunk)),key=len, reverse=True)
            found=True
            for t in combinations(toc,2) :
                for x,y in zip(t[0],t[1]) :
                    if x==y or y=="?" or x=="?" :
                        continue
                    found=False 
                    break
                if not found :
                    break
            if found :
                tot+=len(toc[0])
                break
            ls+=1
    return tot


print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


