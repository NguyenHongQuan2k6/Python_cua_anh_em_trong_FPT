'''
Bubble sort Insertion sort, Selection sort
Efficient sorts: Quick sort, Merge sort, Heap sort
Linear time: Bucket sort, Radix sort
'''

from Heap import MinHeap

def bubbleSort(array):
    length = len(array)
    for i in range(length-1):
        swapped = False
        for j in range(length-i-1):
            if array[j] < array [j+1]:
                array[j], array[j+1] = array[j+1], array[j]
                swapped = True
        if not swapped:
            break
        disp(array)
    
def insertionSort(array):
    length = len(array)
    for i in range(1, length):
        temp = array[i]
        j = i-1
        while j >=0 and array[j] > temp:
            array[j+1] = array[j]
            j -= 1
        array[j+1] = temp
#         disp(array)
        
def selectionSort(array):
    length = len(array)
    for i in range(0, length):
        minIdx = i
        for j in range(i+1, length):
            if array[minIdx] > array[j]:
                minIdx = j
        array[i], array[minIdx] = array[minIdx], array[i]
        disp(array)
        
def quickSort(array):
    length = len(array)
    def _quickSort(array, start, end):
        if start >= end:
            return
        pivot = end
        swap_marker = start - 1
        for current in range(start, end + 1):
            if array[current] <= array[pivot]:
                swap_marker += 1
                if current > swap_marker:
                    array[swap_marker], array[current] = array[current], array[swap_marker]
        pivot = swap_marker
        disp(array)
        
        _quickSort(array, start, pivot - 1)
        _quickSort(array, pivot + 1, end)
    _quickSort(array, 0, length - 1)
    
def mergeSort(array):
    length = len(array)
    
    def _mergeSort(array, sIdx, eIdx):
        mIdx = (sIdx + eIdx) // 2
        if sIdx >= eIdx: return
        _mergeSort(array, sIdx, mIdx)
        _mergeSort(array, mIdx+1, eIdx)
        merge(array, sIdx, eIdx)
        
    def merge(array, sIdx, eIdx):
        mIdx = (sIdx + eIdx) // 2
        L = array[sIdx:mIdx+1]
        R = array[mIdx+1:eIdx+1]
        i = j = 0
        k = sIdx
        while i<len(L) and j<len(R):
            if L[i] < R[j]:
                array[k] = L[i]
                i += 1
            else:
                array[k] = R[j]
                j += 1
            k += 1
        while i<len(L):
            array[k] = L[i]
            i += 1
            k += 1
        while j<len(R):
            array[k] = R[j]
            j += 1
            k += 1
        disp(array)
    _mergeSort(array, 0, length-1)


def heapSort(array):
    n = len(array)
    mH = MinHeap(n)
    for i in array:
        mH.insert(i)
    for i in range(n):
        array[i] = mH.arrayNodes[0].data
        mH.delete(array[i])
    disp(array)
    
#     n = len(array)
#     def heapifyDown(array, n, i):
#         largest = i
#         l = 2 * i + 1
#         r = 2 * i + 2
#         if l < n and array[largest] < array[l]:
#             largest = l
#         if r < n and array[largest] < array[r]:
#             largest = r
#         if largest != i:
#             array[i], array[largest] = array[largest], array[i]
#             heapifyDown(array, n, largest)
#     
#     for i in range(n // 2, -1, -1):
#         heapifyDown(array, n, i)
#     
#     for i in range(n-1, 0, -1):
#         array[i], array[0] = array[0], array[i]
#         heapifyDown(array, i, 0)
#     disp(array)
#  
def bucketSort(array):
    nBuckets = 3
    # create 3 buckets
    buckets = [[] for i in range(nBuckets)]
    for x in array:
        if x <= 3: buckets[0].append(x)
        elif x <= 7: buckets[1].append(x)
        else: buckets[2].append(x)
    print(buckets)                
    array = []
    for bucket in buckets:
        insertionSort(bucket)
        array += bucket 
    print(array)
    
def radixSort(array):
    # find number of digits of max number
    maxNum = max(array)
    nLoops = len(str(maxNum))
    for i in range(nLoops):
        # push array to n lists
        nLists = [[] for i in range(10)]
        for x in array:
            lIdx = (x // 10**i) % 10
            nLists[lIdx].append(x)
        print(nLists)
        # pull nLists to array
        array = []
        for l in nLists:
            array += l
    disp(array)

def disp(array):
    length = len(array)
    for i in range(length):
        print(array[i], end = '  ')
    print()
        
array = [3,0,9,6,8,7,4,2,5,1]       
# bubbleSort(array)
# insertionSort(array)
# selectionSort(array)
# quickSort(array)
# mergeSort(array)
heapSort(array)
# bucketSort(array)
# array = [123, 427, 690, 320, 564, 678, 1024]
# radixSort(array)
