def longest_subsequence(**args):
    hashmap = {}
    longest_sub_length = 0
    for num in a:
        hashmap[num] = False

    for num in a:
        next_num = num + 1
        current_length = 1
        prev_num = num - 1

        while next_num in hashmap and not hashmap[next_num]:
            current_length += 1
            hashmap[next_num] = True
            next_num += 1
            

        while prev_num in hashmap and not hashmap[prev_num]:
            current_length += 1
            hashmap[prev_num] = True
            prev_num -= 1
            

        longest_sub_length = max(longest_sub_length,current_length)

    return longest_sub_length
    
if __name__ == "__main__":
    a = [5,8,1,6,3,2]
    print(longest_subsequence())