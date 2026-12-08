def alternate(**args):
    return [s[x] for x in range(0,len(s),2)]

if __name__ == "__main__":
    s = list(map(int,input("Enter the arrays::").split()))
    print(alternate())