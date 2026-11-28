Problem 1:
Merge Sort: For this algorithm, I used the pseudocode from the lecture as my base, splitting the dividing of the list in one function and the merging lists back together in another. The while loop from the pseudocode iterates until one list is appended to the result list and then my algorithm uses an if statement checking the iterating integers against the list lengths to determine which list still has elements missing from the results and from which position to do so.
This algorithm is in the file merge.py and was run from my local downloads as such:
py /c/users/jmd.../merge.py < /c/users/jmd.../sort#.txt

Quick Sort: For this algorithm, I kept with the illustration from class of pivoting with the final element of the list. I kept this sorting to one function, going through a for loop to create 2 lists based on relative position to the pivot. The recursion is done in the return as the relative position to the pivot gets the position and the recursion ensures that it is done enough times to guarantee accurate sorting. This means that returning the elements first the less than list, then the pivot, and finally the greater than list will be properly sorted.
This algorithm is in the file quick.py and was run from my local downloads as such:
py /c/users/jmd.../quick.py < /c/users/jmd.../sort#.txt

Insert Sort: This algorithm splits the work between 2 while loops. The first handles the first half of how the insert sort works by finding how much of the list from left to right is already sorted. Then the second is nested with the outer going left to right and then the inner going right to left moving each element to its proper place in the sorted end of the list.
This algorithm is in the file insert.py and was run from my local downloads as such:
py /c/users/jmd.../insert.py < /c/users/jmd.../sort#.txt

The test files for this problem are named as sort###

Problem 2:
The radix sort takes a list of strings as input as the function I use to read files from standard in automatically uses string. As such, my algorithm inserts leading 0s for all numbers that are fewer than the maximum number of digits in a number in the list. This is done in a for loop going through the input, checking the number of characters for each number against the maximum, and adding leading 0(s) depending on the difference between the 2. Then for the actual sorting I use nested loops, the outer loop a while loop to go through each digit in every number in the list and then the inner is a for loop to go through the elements of the list. The inner loop then is an if statement placing each number in one of 10 buckets depending on the value in that digit. Once all elements are placed in a bucket, the list is put back together from all of the buckets. This helps maintain stability from one digit to the next. This is needed to maintain stability as after the single digit the relative position for buckets is dictated by the previous digits. The order of 2 numbers placed in one bucket in the tens will go in depends on the single digit bucket each was placed in.
This algorithm is in the file radix.py and was run from my local downloads as such:
py /c/users/jmd.../radix.py < /c/users/jmd.../radix#.txt

The test files for this problem are named as radix###


Problem3:
This algorithm places the proposers and receivers into nested dictionaries to be run in the function. The proposers' dictionary has each proposer as a key and then a subdictionary with ranks from 1 to n as the keys and then the receivers as values. As the function needs to move down proposers' preferences list, making the rank the value allows for looking up receivers accordingly. The receiver dictionary has the receivers as keys with a subdictionary as the value with proposers as the keys and their rankings of the proposers as the values. This is done so that when a proposer matches to a currently matched receiver, the receiver's ranking for each can be called and compared. The function also takes a list of the participants and the number of pairs that should be made at the end as arguments. Current matches are also kept in a dictionary, with receivers as the keys and the proposers as the values. Receivers are the keys as whether or not they are already matched is needed for the algorithm to function. Unmatched men are placed at the start of the function into a list that works as my queue for proposers. The current proposer is popped from index 0 of the queue. If the proposer is preferred by the receiver's current match, then the current match is appended to the end of the queue or else the proposer is placed back at the end of the queue. This structuring guarantees that the final matching is stable as proposer's preferences are looked at to make matches and then receiver's preferences are given additional weight as the tie-breaker when matched receivers are proposed to.
This algorithm is in the file GaleShapley.py and was run from my local downloads as such:
py /c/users/jmd.../galeshapley.py < /c/users/jmd.../marriage_##.txt