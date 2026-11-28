#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# defining a quick sort function that can be run on a list of numbers
def quicksort(num):
    # if the list is 1 number or none
    if len(num) <= 1:
        # just return the list
        return num

    # set the last number in the list as the pivot to be sorted against
    pivot = num[-1]
    # empty list for numbers less than the pivot
    less = []
    # empty list for number greater than the pivot
    great = []

    # for loop iterating through the list less the final number
    for i in num[0:-1]:
        # if the current element is less than the pivot
        if i < pivot:
            # append to the less than list
            less.append(i)
        # else it is greater than or equal to the pivot
        else:
            # append to the greater than list
            great.append(i)

    # return the combination of the less than list run through the quicksort function, the pivot, and
    # the greater than list run through quicksort
    return quicksort(less) + [pivot] + quicksort(great)


# In[ ]:


# import sys library for standard in, out
import sys


# In[ ]:


# variable for file from standard in
file = sys.stdin
# empty list for input from standard in
nput = []

# for loop going through the list by line
for line in file:
    # extend the input file with the line split by element with comma and space
    nput.extend(line.split(", "))

# line comprehension updating the input list to integers
nput = [int(x) for x in nput]

# write the input to standard out
sys.stdout.write(f"{nput}\n")
# run the input through quicksort and write result to standard out
sys.stdout.write(str(quicksort(nput)))

