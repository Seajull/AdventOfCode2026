import sys, re, os

def partOne(inpu) :
    with open(inpu,"r") as inp :
        dic={}
        for i in inp :
            if i[:-1] not in dic :
                dic[i[:-1]]=1
            else :
                dic[i[:-1]]+=1
        ds={k: v for k, v in sorted(dic.items(),key=lambda item: item[1],reverse=True)}
        result=1
        for i in list(ds.items())[0:3] :
            result=result*int(i[0])
    return result

print()
print("==> PART ONE <==")
print(partOne(sys.argv[1]))
print()

def partTwo(inpu) :
    with open(inpu,"r") as inp :
        dic={}
        for i in inp :
            if i[:-1] not in dic :
                dic[i[:-1]]=1
            else :
                dic[i[:-1]]+=1
        ds={k: v for k, v in sorted(dic.items(),key=lambda item: item[1])}
        result=1
        for i in list(ds.items())[0:3] :
            result=result*int(i[0])
    return result


print("==> PART TWO <==")
print(partTwo(sys.argv[1]))
print()


