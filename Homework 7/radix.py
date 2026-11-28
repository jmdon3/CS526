#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# defining radix sort function to be run on a list of numbers stored as strings
def radixsort(num):
    # list comprehension to get the most amount of digits numbers in the list have, stored in a variable
    digits = max(len(x) for x in num)
    # empty list to store elements after each digit is checked for maintaining stability
    exp = []

    # for loop going through elements in the list
    for a in num:
        # if the current element has the max digits in the list
        if len(a) == digits:
            # just add it to the new list
            exp.append(a)
        # else it is smaller than the max
        else:
            # add element to the new list with leading zeroes depending on the difference of max digits and how long this one is
            exp.append("0" * (digits - len(a)) + a)

    # iterable to go through digits, starting at -1
    i = -1
    # while loop to look at each digit of an element
    while i >= (digits * -1):
        # empty lists for number 0 - 9 for digit buckets
        z, o, tw, th, fo, fi, si, se, e, n = [], [], [], [], [], [], [], [], [], []

        # for loop to check each element of the list
        for j in exp:
            # storing the digit being checked from the element
            c = j[i]
            # if that digit is 0, add to 0 bucket
            if c == "0":
                z.append(j)
            # if it is 1, add to 1 bucket
            elif c == "1":
                o.append(j)
            # 2 bucket
            elif c == "2":
                tw.append(j)
            # 3 bucket
            elif c == "3":
                th.append(j)
            # 4 bucket
            elif c == "4":
                fo.append(j)
            # 5 bucket
            elif c == "5":
                fi.append(j)
            # 6 bucket
            elif c == "6":
                si.append(j)
            # 7 bucket
            elif c == "7":
                se.append(j)
            # 8 bucket
            elif c == "8":
                e.append(j)
            # 9 bucket
            else:
                n.append(j)
        # out of inner loop
        # combine 10 buckets into one list in order
        exp = z + o + tw + th + fo + fi + si + se + e + n

        # subtract one from iterable to move on to next digit
        i -= 1

    # list comprehension converting numbers to integers, removing leading 0s, return list
    return [int(z) for z in exp]


# In[ ]:


# import sys library for standard in, out
import sys


# In[ ]:


# place file from standard in to variable
file = sys.stdin
# empty list for input
nput = []

# for loop to go through file by line
for line in file:
    # split line by elements, add to nput
    nput.extend(line.split())

# new variable, using list comprehension to update input to integers
nums = [int(n) for n in nput]
# write list of integers to standard out
sys.stdout.write(f"{nums}\n")
# run input list of strings through radixsort, write result to standard out
sys.stdout.write(str(radixsort(nput)))

