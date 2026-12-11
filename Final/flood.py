#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# creating a node class for a maxheap
class Node():
    # initialized with a value given
    def __init__(self, value):
        # contains the given value
        self.value = value
        # a parent node
        self.parent = None
        # a left child node
        self.left = None
        # and a right child node
        self.right = None


# In[ ]:


# creating a maxheap class to optimize sorting of cracks with the largest easily removed
# creates functions to insert a node, remove the max value node, print the heap's node count, and the sum of the heap's values
class MaxHeap():
    # defining initialization
    def __init__(self):
        # has a root node attribute
        self.root = None
        # also has a node count
        self.count = 0
        # and a sum 
        self.sum = 0

    # helper swap function, takes 2 nodes as argument
    def _swap(self, prev, cur):
        # give the value of the previous node's the current, and vice versa
        prev.value, cur.value = cur.value, prev.value

    # insert function, takes a value as argument
    def insert(self, value):
        # create the new node with the given value and store in variable
        my_node = Node(value)
        # update the heap count by 1
        self.count += 1
        # update the heap sum by the given value
        self.sum += value

        # if the heap doesn't have a root
        if not self.root:
            # make the new node the root
            self.root = my_node
        # else there is at least one node in the heap
        else:
            # get the binary of the heap's node count (includes the one being inserted)
            bi = bin(self.count)
            # set a current node variable to be the root
            cur = self.root

            # for loop going through the characters of the binary count starting from the 4th, going up to the last but not running on it
            for i in bi[3:-1]:
                # if that character is a 0
                if i == "0":
                    # set the current node to be the current's left child
                    cur = cur.left
                # else it is a 1
                else:
                    # set current node to the curren'ts right child
                    cur = cur.right

            # loop has finished, current node is the parent of the node being inserted
            # if the node doesn't have a left child
            if not cur.left:
                # make the inserted the left child
                cur.left = my_node
            # else there is a left child but no right
            else:
                # set inserted node as the right child
                cur.right = my_node

            # set the inserted node's parent as current
            my_node.parent = cur

            # new variable previous node set to the current node
            prev = cur
            # updating current node to be the inserted node
            cur = my_node

            # while loop to bubble larger values up
            # runs while there is a previous node to bubble up to and as long as the current node's value is greater than its parent's
            while prev and prev.value < cur.value:
                # run the value swap function on the previous and current nodes
                self._swap(prev, cur)
                # set current to be its parent
                cur = prev
                # previous should now be parent of the repointed current
                prev = cur.parent

    
    # defining function to remove the max value from the maxheap
    def extract_max(self):
        # set current variable to be the root
        cur = self.root

        # if there isn't a root
        if not cur:
            # raise an indexerror
            raise IndexError("Heap is empty")
        # elif there is a root but its the only node in the heap
        elif self.count == 1:
            # root should be none
            self.root = None
            # subtract 1 from the count
            self.count -= 1
            # subtract the former root's value from the sum
            self.sum -= cur.value
            # and return that value
            return cur.value

        # else there is more than 1 node, code runs from here
        # get the binary value of the node count
        bi = bin(self.count)
        # put the root's value in a separate variable for storage
        res = cur.value
        # create a new variable last starting from the root
        last = cur

        # for loop going through the binary count's characters from the 4th through the end
        for i in bi[3:]:
            # previous variable to hold the last 
            prev = last
            # if the character is a 0
            if i == "0":
                # move last to be its left child
                last = last.left
            # else a 1
            else:
                # move last to the right child
                last = last.right

        # loop has finished, current is still the root, last is the last node added
        # set current's value to be the stored in the last node added
        cur.value = last.value

        # prev is the parent of the last node added
        # if it has a right child
        if prev.right:
            # remove link to the right child
            prev.right = None
        # else it doesn't
        else:
            # remove link to the left child
            prev.left = None

        # decrease node count by one
        self.count -= 1
        # subtract the root's previous value from the sum
        self.sum -= res

        # while loop to bubble down the value moved from the last node added up to the root
        # runs while the current node has a child
        while cur.left:
            # if the current root has a right child 
            if cur.right:
                # create a child variable that is the greater of the 2 children's values
                child = cur.left if cur.left.value == max(cur.left.value, cur.right.value) else cur.right
            # else it only has a left child
            else:
                # child must be the left child
                child = cur.left

            # if the current node's value is less than it's larger child's
            if cur.value < child.value:
                # swap the values
                self._swap(cur, child)
                # and point the current variable to its child
                cur = child
            # else it is greater than or equal, node is in place
            else:
                # break out of the loop
                break

        # loop has finished, heap is reorganized with new maximum at top with heap logic intact
        # return the extract maximum value
        return res

    # defining a heap length function, will be used to account ensure there is an active crack and to properly account for crack growth
    def __len__(self):
        # just returns the heap's stored count
        return self.count

    # defining a heap sum function for tracking the rising water levels from the unrepaired cracks
    def __sum__(self):
        # just returns the stored sum
        return self.sum


# In[ ]:


# defining a function that answers whether the given conditions will result in a flooded village
# takes the number of cracks in the input, water threshold for flood condition, amount of water that drains per time unit, and a dictionary of cracks
def flood(num, threshold, drain, cracks):
    # if the number of keys matches the number of cracks
    # cracks will all be sealed as they form. village will be safe and water level will never rise
    if len(cracks) == num:
        # return safe message with max water level 0
        return f"SAFE\n0"
    # variable for time elapsed starting at 0
    tim = 0
    # variable to track the current water level
    water_lvl = 0
    # variable to track the highest water level for safe results
    max_lvl = 0
    # variable to track number of cracks sealed
    sealed = 0
    # and a maxheap for active cracks
    active = MaxHeap()

    # while loop to run until the number of sealed cracks equals the amount from the input file
    while sealed < num:
        # convert the current time to a string
        lkup = str(tim)
        # if that time is a key in the cracks dictionary
        if lkup in cracks:
            # run a for loop that goes through the value, a list, to that key by element
            for c in cracks[lkup]:
                # insert a node with the value from the cracks dictionary subtracted by the time value of when it appears
                # subtraction of time done to account for how much previously added cracks that haven't been sealed grow
                # saves from updating values in the heap as time passes
                active.insert(c - tim)

        # if there are any nodes in the active cracks heap
        if active.__len__() > 0:
            # remove the largest value from the heap
            active.extract_max()
            # increase the count of sealed cracks by 1
            sealed += 1
            # increase the current water level by the sum of active cracks in the heap
            water_lvl += active.__sum__()
            # increase again using the product of the number of active cracks and time passed
            water_lvl += (active.__len__() * tim)

        # whether or not there is an active crack, water still drains
        # if the current water level is less than or equal to the amount drained per time value
        if water_lvl <= drain:
            # set water level to 0
            water_lvl = 0
        # else it is larger
        else:
            # can subtract the values and store the difference in current water level
            water_lvl -= drain

        # all water level changes are calculated for this time period, set max water level to the max between the current max and the current level
        max_lvl = max(max_lvl, water_lvl)

        # if the current water level equals or exceeds the threshold
        if water_lvl >= threshold:
            # return the flood message with the required stats
            return f"FLOOD\n{tim}\n{water_lvl}"
        # threshold hasn't been hit
        # elif the number of sealed cracks matches the amount from the input file
        elif sealed == num:
            # continue back to top of while loop which will end loop as conditions have been met
            continue

        # else village hasn't been flooded and there are still cracks remaining
        # plus 1 to time elapsed
        tim += 1

    # loop finished without flood message, village is safe. return safe message with max water level reached
    return f"SAFE\n{max_lvl}"


# In[ ]:


# import sys library for standard in and out
import sys


# In[ ]:


# variable for file from standard in
file = sys.stdin
# variable for number of cracks from input
n = None
# variable for threshold for flood result
flood_threshold = None
# variable for amount of water drained per time interval
water_drain = None
# dictionary variable for cracks from input file 
crack_dict = {}

# for loop going through input file by line
for line in file:
    # if number of cracks hasn't been filled
    if n is None:
        # convert to integer and fill
        n = int(line)
    # elif flood threshold hasn't been filled
    elif flood_threshold is None:
        # convert to integer and fill
        flood_threshold = int(line)
    # elif water drain amount hasn't been filled
    elif water_drain is None:
        # convert and fill
        water_drain = int(line)
    # else this is a crack
    else:
        # split line into elements and store in list variable
        cur = line.split()
        # add line to dictionary
        # use first element as the key, using setdefault to add the key with an empty list as the value if it isn't in the dictionary
        # then appends the second element to the list as an integer
        crack_dict.setdefault(cur[0], []).append(int(cur[1]))

# run information from input through flood function, print result to standard out
sys.stdout.write(flood(n, flood_threshold, water_drain, crack_dict))

