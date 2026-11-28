#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# defining function for insert sorting of a list of numbers
def insertsort(num):
    # checking if the list is one number or none
    if len(num) <= 1:
        # can just return the list as it is already 
        return num

    # iterable for going through the list starting at index 0
    i = 0
    # while loop to go through list to figure out how much from left to right is already relatively sorted
    # use the length of the list minus 1 as the loop looks forward to the next element
    while i < len(num) - 1:
        # if the current element is less than or equal to the next element
        if num[i] <= num[i + 1]:
            # elements are sorted, increase iterable
            i += 1
        # elements are not sorted
        else:
            # break current loop to proceed to the next loop
            break

    # while loop using the same iterable
    # use length of the list here to catch last element
    while i < len(num):
        # set iterable for inner loop with the outer loop's iterable
        j = i
        # while loop up to second element as the loop looks behind
        while j > 0:
            # if the current element is less than the previous element
            if num[j] < num[j - 1]:
                # swap values
                num[j], num[j - 1] = num[j - 1], num[j]
                # decrease iterable by 1
                j -= 1
            # else it is greater than or equal
            else:
                # element is in proper spot, break inner loop
                break

        # iterate outer loop by 1
        i += 1

    # list is sorted, return result
    return num


# In[ ]:


# import sys library for standard in, out
import sys


# In[ ]:


# put file from standard in to variable
file = sys.stdin
# empty list for input from file
nput = []

# for loop going through file by lines
for line in file:
    # split line by elements using comma and space, extend input with result
    nput.extend(line.split(", "))

# line comprehension updating elements to integers
nput = [int(x) for x in nput]

# write input to standard out
sys.stdout.write(f"{nput}\n")
# run insertsort on input, write result to standard out
sys.stdout.write(str(insertsort(nput)))

