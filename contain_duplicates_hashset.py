def contain_duplicates(**args):
    hashset = set()
    for num in a:
        if num in hashset:
            return True
        hashset.add(num)
    return False

if __name__ == "__main__":
    a = list(map(int,input("Enter the list of numbers::").split())) #1 5 7 2 3 2
    print(contain_duplicates())
