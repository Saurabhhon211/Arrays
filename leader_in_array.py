def leader(**args):
    l = []
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[i]<a[j]:
                break
        else:
            l.append(a[i])
    return l
                

if __name__ == "__main__":
    a = list(map(int,input().split()))
    print(leader())