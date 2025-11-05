# Linear Search
# Azhi Amin
# 04/11/2025
# OCR AS Computer Science

import random

nlist = [random.randrange(1,101) for i in range(10000)]
found = False
numFound = 0
foundPos = []
print(nlist)

#user enters search term
searchTerm = int(input("Enter a search term: "))

#sets the index for each data item in the list
for i in range(len(nlist)):
    
    #checks to see if the search item is in the list, and if so outputs the data item and the index it is located at
    if searchTerm == nlist[i]:
        numFound += 1
        foundPos.append(str(i))
        found = True

foundPos = ", ".join(foundPos)

#if the data item is found, outputs the data item, the number of times found in the list and the indexes it was found at
if found == True:        
    print(f"Data item '{searchTerm}' found {numFound} times.\nPositions: {foundPos}.")
#if the data item is not found, outputs the following statement
else:
    print(f"Data item '{searchTerm}' not found.")
