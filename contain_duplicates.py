def contain_duplicates(**args):
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[i] == a[j]:
                return True
    return False


if __name__ == "__main__":
    a = list(map(int,input("Enter Numbers::").split()))
    print(contain_duplicates())