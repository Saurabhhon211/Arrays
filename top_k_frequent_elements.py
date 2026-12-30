def frequent_elements(**args):
    bucket = [[] for _ in range(len(n))]
    hashmap = {}
    for ele in n:
        if ele not in hashmap:
            hashmap[ele] = 1
        else:
            hashmap[ele] += 1

    for ele,freq in hashmap.items():
        bucket[freq].append(ele)
    result = []
    for i in reversed(range(len(bucket))):
        if bucket[i]:
            for value in bucket[i]:
                if len(result) < 2:
                    result.append(value)
                else:
                    return result
    return result


if __name__ == "__main__":
    n = [5,5,5,6,6,7,8,9]
    k = 2
    print(frequent_elements())