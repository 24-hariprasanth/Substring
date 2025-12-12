def count_subsequence(genome, sequence):
    list=[]
    list1=[]
    l1=len(genome)
    l2=len(sequence)
    for i  in range(l1):
        if(genome[i]==sequence[0]):
            list.append(i)
    list1=list.copy()
    for i in range(l2):
        for j in list1:
            if(j+i>=l1 or genome[j+i]!=sequence[i]):
                list.remove(j)
        list1=list.copy()
    return len(list)
gen=input("Enter the genome string :")
seq=input("Enter the sequence string :")
print(count_subsequence(gen, seq))
