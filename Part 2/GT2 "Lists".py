list1 = [1, 3, 5, 7, 9]
list2 = [2, 4, 6, 8, 10, 12, 14]

def sum_lists(list1, list2):
    # First, let's find which list is longer.
    if len(list1) > len(list2):
        longer_list = list1
        shorter_list = list2
    else:
        longer_list = list2
        shorter_list = list1
    # Now, time for a for loop. list1[i] + list2[i] = reslist[i]. 
    # We need to use yield, though. 
    # And we need to lop explicitly in the range of the longer list 
    # (there are missing elements that would give us indexerror, we'll treat them as zeros.)
    for i in range(len(longer_list)):
        if i < len(shorter_list):
            yield longer_list[i] + shorter_list[i]
        else:
            yield longer_list[i] + 0

# We could potentially use zip_longest from itertools, but then there is no need for yield. Which isn't exactly suitable for the task lol

# Now we test?
if __name__ == "__main__":
    result = list(sum_lists(list1, list2))
    print(result)  # Output: [3, 7, 11, 15, 19, 12, 14]

# It works btw
