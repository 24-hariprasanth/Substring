def code(s1,s2):
    list=[]
    list1=[]
    l1=len(s1)
    l2=len(s2)
    for i  in range(l1):
        if(s1[i]==s2[0]):
            list.append(i)
    list1=list.copy()
    for i in range(l2):
        for j in list1:
            if(j+i>=l1 or s1[j+i]!=s2[i]):
                list.remove(j)
        list1=list.copy()
    return len(list)
print(code("AGGCTATTGCTTTGCT","GCT"))