#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# defining function to get longest descending path on mountain
# takes map of mountain as a matrix, the number of rows in the matrix, and number of columns in matrix as arguments
def ski_run(matrix, rows, cols):
    # creating a second matrix to store memoized path lengths
    mem = [[0] * cols for i in range(rows)]
    # list of tuples with coordinate movements to each neighboring position in the matrix
    nei = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

    # defining internal function to handle the actual memoization, takes coordinates as argument
    def memo(r, c):
        # if these coordinates are not 0 in the memoization matrix
        if mem[r][c] != 0:
            # return that number
            return mem[r][c]

        # setting distance travelled to 0 to count distance rather than positions visited
        dist = 0

        # for loop going through the neighbors list
        for dr, dc in nei:
            # creating neighbor coordinates by summing current coordinates with neighbor tuples
            nr, nc = r + dr, c + dc
            # if these neighbor coordinates are valid to the matrix
            # and the neighbor altitude is less than the current altitude
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] < matrix[r][c]:
                # update distance travelled to be one more than the neighbor's distance
                dist  = max(dist, 1 + memo(nr, nc))

        # setting the current position in the memoization matrix to the new calculated distance travelled
        mem[r][c] = dist
        # returning that distance travelled as the result of the function
        return dist

    # variable to store the result integer
    res = 0
    # for loop going through rows in the memoization matrix
    for r in range(rows):
        # inner loop to go through columns
        for c in range(cols):
            # update result to the max between result and the memoization function
            res = max(res, memo(r, c))

    # loops have finished, return the result
    return res


# In[ ]:


# importing sys library for standard in and out
import sys


# In[ ]:


# store file from standard in with a variable
file = sys.stdin

# variables to store information from file
# number of rows
m = None
# number of columns
n = None
# list for the map matrix of the mountain
mountain = []

# for loop going through the file by line
for line in file:
    # if row count hasn't been updated
    if m is None:
        # store line as row count
        m = int(line)
    # elif column count isn't updated
    elif n is None:
        # store line here
        n = int(line)
    # else is part of the map
    else:
        # list comprehension updating the data from the line to be series of integers
        # append that list to the mountain list
        mountain.append([int(i) for i in line.split()])

# run ski run function on mountain map, row count, column and write result to standard out
sys.stdout.write(str(ski_run(mountain, m, n)))

