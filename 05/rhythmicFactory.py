import sys, re, os
from itertools import product

def partOne(inpu) :
    with open(inpu,"r") as inp :
        numb=[]
        for i in inp :
            instr=i[:-1].replace("[","").replace("]","").split(" ")
        for c in product(instr,repeat=3) :
            scr=0
            for op in c :
                if "*" in op :
                    scr=scr*int(op[1:])
                elif "/" in op :
                    scr=scr//int(op[1:])
                elif "->" in op :
                    res=re.search("(\d+)->(\d+)",op)
                    scr=int(str(scr).replace(res.group(1),res.group(2)))
                elif "oct" in op :
                    scr=int(format(scr,"o"))
                elif "bksp" in op :
                    scr=str(scr)[:-1]
                    if scr=="" :
                        scr=0
                    else :
                        scr=int(scr)
                else :
                    scr=int(str(scr)+op)
            if scr not in numb :
                numb.append(scr)
    return sum(numb)

print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,"r") as inp :
        numb=set()
        for i in inp :
            instr=i[:-1].replace("[","").replace("]","").split(" ")
        new=[0]
        while new :
            old=new
            new=[]
            for number in old :
                for op in instr :
                    scr=button(op,number)
                    if len(str(scr))>4 :
                        continue
                    if scr not in numb :
                        numb.add(scr)
                        new.append(scr)
    return sum(numb)


def button(op,scr) :
    if "*" in op :
        scr=scr*int(op[1:])
    elif "/" in op :
        scr=scr//int(op[1:])
    elif "->" in op :
        res=re.search("(\d+)->(\d+)",op)
        scr=int(str(scr).replace(res.group(1),res.group(2)))
    elif "oct" in op :
        scr=int(format(scr,"o"))
    elif "bksp" in op :
        scr=str(scr)[:-1]
        if scr=="" :
            scr=0
        else :
            scr=int(scr)
    else :
        scr=int(str(scr)+op)
    return(scr)


print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


