#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# defining function for merge sort on a list of numbers
def mergesort(num):
    # if statement for base case where the list is 1 or 0 numbers long
    if len(num) <= 1:
        # just return the list
        return num

    # calculating the middle and making it an integer so that it can be used for indexing
    center = len(num)//2
    # calling the sort function on the left half of the input
    # 1 less than right if there are an odd number of numbers
    left = mergesort(num[0:center])
    # calling the sort function on the right half of the input
    right = mergesort(num[center:])

    # call the merge function on the 2 halves that have been sorted
    return merge(left, right)

# defining merge function
# helper for the sort that makes the divided list whole
def merge(a, b):
    # empty list to put the result
    res = []
    # count variable for list a
    i = 0
    # count variable for list b
    j = 0
    # while loop that keeps until one of i or j meet the list's length
    while len(a) > i and len(b) > j:
        # if the current element from a is less than or equal to the current element from b
        if a[i] <= b[j]:
            # append current element from a to the result list
            res.append(a[i])
            # update iterable i for a
            i += 1
        # else b is smaller
        else:
            # append current element from b to the result list
            res.append(b[j])
            # update iterable j for b
            j += 1

    # one list has been fully appended to the result list
    # if i matches the length of a
    if len(a) == i:
        # extend result with the remainder of b
        res.extend(b[j:])
    # else j matches b
    else:
        # extend result with the remainder of a
        res.extend(a[i:])

    # return the final resulting list
    return res


# In[ ]:


# import sys library for standard in and out
import sys


# In[ ]:


# variable for the file from standard in
file = sys.stdin
# empty list for the contents of the file
nput = []

# for loop going through the file by line
for line in file:
    # split the line by elements using comma and space
    # put into input variable
    nput.extend(line.split(", "))

# list comprehension of input converting each element into an integer
nput = [int(x) for x in nput]

# write the input to standard out
sys.stdout.write(f"{nput}\n")
# run merge sort function on the input, write result to standard out
sys.stdout.write(str(mergesort(nput)))

