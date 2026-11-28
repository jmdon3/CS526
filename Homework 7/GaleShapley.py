#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# import sys library
import sys


# In[ ]:


# variable for file from standard in
file = sys.stdin
# variable assigned none for number of pairs from file
pairs = None
# empty list for proposers and their ranks
proposers = []
# empty list for receivers and their ranks
receivers = []
# empty list for participants from file
participants = []
# empty list to handle transition from proposers to receivers
pre = []

# for loop going through file by line
for line in file:
    # if stripping the line gets no elements
    if not line.strip():
        # continue to next line
        continue
    # if pairs is still none, first filled line
    if pairs is None:
        # assign to variable
        pairs = line
        # convert to integer
        pairs = int(pairs)
        # if that integer is less than 1
        if pairs < 1:
            # raise value error
            raise ValueError("Negative number of pairs is not allowed")
    # if the filler list is smaller than the number of pairs
    elif len(pre) < pairs:
        # append split line to filler
        pre.append(line.split())
        # append the first element of the line (last sublist added to filler list) to participants list
        participants.append(pre[-1][0])
    # if filler is the same as the number of pairs and proposers list is empty
    elif len(pre) == pairs and len(proposers) == 0:
        # proposers should copy filler
        proposers.extend(pre)
        # empty filler
        pre = []
        # current line should now be appended to filler list
        pre.append(line.split())
        # and add to participants list
        participants.append(pre[-1][0])
    # or else file is still going with content and exceeded the number of participants
    else:
        # raise value error
        raise ValueError("Uneven number of proposer and receivers")

# loop has finished, move filler list to receivers
receivers.extend(pre)
# if the size of either proposers or receivers doesn't match pairs
if len(proposers) != pairs or len(receivers) != pairs:
    # raise value error
    raise ValueError("Uneven number of proposers and receivers")

# empty dictionary for proposers
propd = {}
# empty dictionary for receivers
recvd = {}

# for loop going through proposers list
for i in proposers:
    # assigning the proposer in the first element a variable
    ind = i[0]
    # assigning proposer's preferences in another variable
    prefs = i[1:]

    # if list of preferences converted to set to check for duplicates doesn't match the number of pairs
    if len(set(prefs)) != pairs:
        # raise value error
        raise ValueError("Duplicate or incomplete ranking detected")
    # if any of the preferences aren't in the receiver's half of participants
    if any(r not in participants[pairs:] for r in prefs):
        # raise value error
        raise ValueError("Invalid receiver ranked")

    # list comprehension of preferences filling in proposer dicitionary with enumerate from 1
    # proposer is the key and the value is another dictionary with an enumerated rank as key and the list of preferences are the values 
    propd[ind] = {rank:r for rank, r in enumerate(prefs, start = 1)}
            
# for loop going through receivers list
# mostly same as proposers
for i in receivers:
    # assigning receivers and preferences to variables
    ind = i[0]
    prefs = i[1:]

    # separate if statements checking that there are the correct number of unique preferences
    if len(set(prefs)) != pairs:
        raise ValueError("Duplicate or incomplete ranking detected")
    # and that preferences are within the proposers half of the participants list
    if any(r not in participants[0:pairs] for r in prefs):
        raise ValueError("Invalid receiver ranked")

    # then filling in receiver dictionary with list comprehension and enumerate
    # receiver is the key with a dictionary as value but now proposers are the keys and their ranks are the values
    recvd[ind] = {r:rank for rank, r in enumerate(prefs, start = 1)}


# In[ ]:


# defining a function for Gale Shapley stable matching
# takes a dictionaries of proposers and receivers, a list of participants, and the number of participants as arguments
def galshap(prop, rece, part, num):
    # queue for proposers from the first half of the participants list
    proqueue = part[0:num]
    # list comprehension to create a check dictionary of proposers, with proposers the keys and 1 as the value for all
    # for determining where on their preferences list to be matchmaking
    check = {p:1 for p in proqueue}
    # empty dictionary for results
    res = {}

    # while loop to continue while there is anyone in the proposers queue
    while proqueue:
        # popping the first proposer from the queue and storing in a variable
        cur = proqueue.pop(0)
        # getting the preference rank to be checked for the current proposer and putting in variable
        rank = check[cur]
        # getting value from proposer preferences dictionary and storing in variable
        rec = prop[cur][rank] 
        # updating the value for the current proposer in the check dictionary by 1 in case he is placed back in the queue
        check[cur] += 1

        # if the receiver proposed to is not in the result dictionary ie hasn't been proposed to
        if rec not in res:
            # add receiver to results as key with the propser as the value
            res[rec] = cur
        # else has been proposed to
        else:
            # get the previous proposer and store in variable
            match = res[rec]

            # if the receiver's rank for the current proposer is lower than their rank for their current match
            if rece[rec][cur] < rece[rec][match]:
                # update the results to have the current proposer as their receiver's value
                res[rec] = cur
                # append the now previous match to the end of the proposer queue
                proqueue.append(match)
            # else the receiver prefers their current match
            else:
                # place the current proposer to the end of the proposer queue 
                proqueue.append(cur)

    # while loop has finished
    # none variable for final formatting of results
    fin = None

    # for loop going through receivers' half of participants list
    for i in part[num:]:
        # if final variable is still none, ie first run of loop
        if not fin:
            # set final variable with the receiver's value in the results dictionary and the receiver
            fin = f"{res[i]} {i}"
        # else later ones
        else:
            # add receiver's value from results and receiver with carriage return at start for formatting
            fin += f"\n{res[i]} {i}"

    # return final result string
    return fin


# In[ ]:


# run Gale Shapley function on dictionaries, list, and number of pairs from standard in
# write results to standard out
sys.stdout.write(galshap(propd, recvd, participants, pairs))

