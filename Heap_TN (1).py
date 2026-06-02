class MinHeap:
    class Node:
        def __init__(self, x):
            self.data = x
        
    def __init__(self, cap = 5):
        self.capacity = cap
        self.length = 0
        self.arrayNodes = [''] * cap
        
    def isEmpty(self):
        return self.length == 0
    
    def isFull(self):
        return self.length == self.capacity
    
    def increaseCap(self):
        newCap = int(1.5*self.capacity) 
        newArray = [""] * newCap
        for i in range(self.length):
            newArray[i] = self.arrayNodes[i] #copy old array to new array
        self.arrayNodes = newArray
        self.capacity = newCap
    
    def insert(self, x):
        if self.isFull(): self.increaseCap()
        self.arrayNodes[self.length] = self.Node(x)
        self.length += 1
        self.heapifyUp(self.length - 1)
        
    def heapifyUp(self, idx):
        pIdx = (idx - 1) // 2
        if pIdx < 0 or self.arrayNodes[pIdx].data <= self.arrayNodes[idx].data: return
        temp = self.arrayNodes[pIdx].data
        self.arrayNodes[pIdx].data = self.arrayNodes[idx].data
        self.arrayNodes[idx].data = temp
        self.heapifyUp(pIdx)
        
    def heapifyDown(self, idx):
        lIdx = idx * 2 + 1
        rIdx = idx * 2 + 2
        nIdx = idx
        if lIdx < self.length and self.arrayNodes[lIdx].data < self.arrayNodes[nIdx].data:
            nIdx = lIdx
        if rIdx < self.length and self.arrayNodes[rIdx].data < self.arrayNodes[nIdx].data:
            nIdx = rIdx
        if idx != nIdx:
            temp = self.arrayNodes[nIdx].data
            self.arrayNodes[nIdx].data = self.arrayNodes[idx].data
            self.arrayNodes[idx].data = temp
            self.heapifyDown(nIdx)
        
    def search(self, key)->int:
        # breadth first search
        for i in range(self.length):
            if self.arrayNodes[i].data == key:
                return i
        return -1
    
    def delete(self, x):
        if self.isEmpty():
            print('Heap is empty.')
            return
        
        idx_to_delete = self.search(x)
        if idx_to_delete == -1:
            print('Value not found!')
            return
        
        self.arrayNodes[idx_to_delete] = self.arrayNodes[self.length - 1]
        self.length -= 1
        self.heapifyDown(idx_to_delete)
        self.heapifyUp(idx_to_delete)
        
    def disp_(self):
        def inOrder(idx):
            if idx >= self.length: return
            lIdx = idx * 2 + 1
            rIdx = idx * 2 + 2
            inOrder(lIdx)
            print(self.arrayNodes[idx].data, end = '  ')
            inOrder(rIdx)
        print('in order')
        inOrder(0)
        print('\n')
        
        def preOrder(idx):
            if idx >= self.length: return
            lIdx = idx * 2 + 1
            rIdx = idx * 2 + 2
            print(self.arrayNodes[idx].data, end = '  ')
            preOrder(lIdx)
            preOrder(rIdx)
        print('pre order')
        preOrder(0)
        print('\n')
#                    
# mH = MinHeap()
# 
# mH.insert(3)
# mH.insert(5)
# mH.insert(6)
# mH.insert(11)
# mH.insert(8)
# mH.insert(7)
# mH.insert(16)
# mH.disp_()
# 
# mH.delete(3)
# mH.disp_()

        
    
    