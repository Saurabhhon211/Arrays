def two_sum(**args):
    s = []
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[i]+a[j] == target:
                s.append(i)
                s.append(j)
    return s


if __name__ == "__main__":
    a = list(map(int,input("Enter the List of Numbers::").split())) # 8 5 4 15 12 7 2
    target = int(input("Enter the target::"))                       # 11
    print(two_sum()) 