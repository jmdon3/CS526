#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# creating a disjoint set class to handle which trails are linked and whether or not a single path is possible
class DJSet:
    # a set is initialized with a list of vertices to be linked
    def __init__(self, vertices):
        # it has root attributes which is a dictionary with each vertex is a key
        # and is its own value
        self.root = {v:v for v in vertices}
        # also has a dictionary of ranks for keeping track of the biggest root
        # keys are vertices and they all start at 0 as they are their own root
        self.rank = {v:0 for v in vertices}

    # find function with a site/vertex as an argument
    def find(self, site):
        # if the site's root isn't itself
        if self.root[site] != site:
            # then set its root as the result of another find function on its root
            # ensures single root vertex per segment, which avoids unioning a segment to itself
            self.root[site] = self.find(self.root[site])
        # either way, return the root for the given site
        return self.root[site]

    # union function to link vertices when an edge is chosen in the main function
    # takes 2 vertices as an argument
    def union(self, seta, setb):
        # find the root for vertex a with find function and store in a variable
        roota = self.find(seta)
        # find the root for vertex b with find function and store in a variable
        rootb = self.find(setb)

        # if they don't have the same root
        if roota != rootb:
            # if the rank of root a is less than the rank of root b
            if self.rank[roota] < self.rank[rootb]:
                # root b gets priority, set the root for root a to root b
                self.root[roota] = rootb
            # elif the rank of root a is greater than rank of root b
            elif self.rank[roota] > self.rank[rootb]:
                # root a gets priority, set root for root b to root a 
                self.root[rootb] = roota
            # else then they are equal
            else:
                # arbitrarily prioritize a, set root for root b to root a 
                self.root[rootb] = roota
                # and boost the rank for root a by 1
                self.rank[roota] += 1
            # there were 2 segments that are now unioned as 1, return True that a union was made
            return True
        # roota equals root b, union already happened, return False
        return False

    # check function that takes a list of vertices as an argument
    # for checking the status of chain of trails for completeness
    def check(self, vert):
        # none variable to check if all vertices have the same root
        rootc = None

        # for loop through list of vertices
        for v in vert:
            # variable to put the current vertex's root, using find function
            forroot = self.find(v)

            # if rootc is none, first vertex in loop
            if rootc is None:
                # then set rootc to its root
                rootc = forroot
            # else at least one has been checked
            # elif the first root doesn't match the current root
            elif rootc != forroot:
                # not all sites are linked, return false
                return False

        # loop finished checking all vertices without giving returning false, return true
        return True


# In[ ]:


# defining a function for choosing paths to pave and determine if it Kruskal's algorithm works for this park
# takes a list of sites, sorted list of costs, and a list of trails with paving costs as arguments
def pave_trails(sites, costs, trails):
    # covering single site edge case 
    # if the given park only has one site, no trails need to be paved to link all sites together
    if len(sites) == 1:
        # return success message with no paths paved and a cost of 0
        return f"Trails to pave:\nTotal cost: 0"

    # initialize a disjoint set with the list of sites and store in a variable
    trailset = DJSet(sites)
    # empty string for storing the list of paved trails
    res = ""
    # variable to track the cost of paving
    bill = 0

    # for loop going through each trail cost in the sorted list
    for c in costs:
        # inner for loop that then goes through each trail in the trail list
        for t in trails:
            # if the current cost from the outer loop doesn't match the cost for the current trail
            # stored as the third element in the sublist
            if c != t[2]:
                # continue to the next trail in the list
                continue
            # elif it does match but the root for site 1 is the root for site 2, ie they are already linked
            # using the find function from the disjoint set class
            elif trailset.find(t[0]) == trailset.find(t[1]):
                # continue to the next trail in the list
                continue
            # else the cost matches and the sites aren't currently linked
            else:
                # put the 2 sites into one trail segment using the union function
                trailset.union(t[0], t[1])
                # add the trail to the resolution string formatted as desired
                res += f"  {t[0]} {t[1]} {t[2]}\n"
                # and add the cost to the bill variable
                bill += c

            # trail has been added to the result
            # check if that links all sites in one Kruskal path with check function
            # if the check function returns true
            if trailset.check(sites):
                # then return the success message with desired details
                return f"Trails to pave:\n{res}Total cost: {bill}"

    # loops have finished without linking all sites
    # return fail message
    return  "Cannot connect all sites"


# In[ ]:


# import sys library for standard in and out
import sys


# In[ ]:


# get file from standard in and store in variable
file = sys.stdin

# empty lists to store vertices
vertices = []
# all existing trails that can be paved
traillist = []
# and the cost to pave for each trail
pavecost = []

# for loop going through file by line
for line in file:
    # split the line into separate elements and store in variable as list
    nput = line.split()
    # if there are no vertices in the vertice list
    if len(vertices) == 0:
        # vertice should be this line
        vertices = nput
    # elif vertices is filled and the line has 3 elements in it
    elif len(nput) == 3:
        # convert the third element into an integer
        nput[2] = int(nput[2])
        # append that integer into the pavecost list
        pavecost.append(nput[2])
        # and append the line to the trails list
        traillist.append(nput)

# convert the pave cost list into a set and then back to list to remove duplicates
pavecost = list(set(pavecost))
# sort pavecost ascending so that the function looks at the cheapest to pave trails first
pavecost.sort()

# run the pave trails function on the data from the file and write the results to standard out
sys.stdout.write(pave_trails(vertices, pavecost, traillist))

