import sys, re, os

def partOne(inpu) :
    with open(inpu,"r") as inp :
        prog=[]
        for i in inp :
            prog.append(list(i[:-1]))
        pattern="roygbv"
        for p in prog :
            result=0
            cur="r"
            for j in p :
                po=pattern.index(cur)
                pc=pattern.index(j)
                if pc==po :
                    distance=6
                else:
                    distance=(6+pc-po)%6
#                print(cur,j,po,pc,distance)
                result+=distance
                cur=j
            print(result)
    return 

print()
print("==> PART ONE <==")
partOne(sys.argv[1])
print()

def partTwo(inpu) :
    with open(inpu,"r") as inp :
        prog=[]
        for i in inp :
            prog.append(list(i[:-1]))
        pattern="roygbv"
        for p in prog :
            result=0
            cur="r"
            while p :
                if cur in p :
                    j=cur
                else :
                    ind=1
                    m="v"
                    while m not in p :
                        ind+=1
                        m=pattern[-ind]
                    j=m
                p.remove(j)
                po=pattern.index(cur)
                pc=pattern.index(j)
                if pc==po :
                    distance=6
                else:
                    distance=(6+pc-po)%6
#                print(cur,j,po,pc,distance)
                result+=distance
                cur=j
            print(result)
    return 

print("==> PART TWO <==")
partTwo(sys.argv[1])
print()


