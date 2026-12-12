def twosum(**args):
    hashmap = {}
    for i in range(len(a)):
        difference = target-a[i]
        if difference in hashmap:
            return [hashmap[difference],i]
        hashmap[a[i]] = i


if __name__ == "__main__":
    a = list(map(int,input("Enter the list of numbers::").split()))  # 8 5 4 15 12 7 2
    target = int(input("Enter the Target::")) #11
    print(twosum())