class Node:
    def __init__(self,x):
        self.data=x
        
class ArrayQueue:
    class Node:
        def __init__(self,x):
            self.data=x
    def __init__(self,cap=5):
        self.capacity=cap
        self.length=0
        self.fIdx=-1
        self.ArrayNodes=['']*cap
        
    def isempty(self):
        return self.length==0
    
    def isfull(self):
        return self.length==self.capacity
    
    def enqueue(self,x):
        newNode=Node(x)
        if self.isempty():
            self.fIdx=0
            self.ArrayNodes[self.length]=newNode
            self.length+=1
            return
        if self.isfull():
            self.increasecap()
        idxtoinsert=(self.fIdx + self.length)%self.capacity
        self.ArrayNodes[idxtoinsert]=newNode
        self.length+=1
    
    def increasecap(self):
        newcap = int(self.capacity * 1.5) if self.capacity > 0 else 1
        newArray = [''] * newcap
        for i in range(self.length):
            idx = (self.fIdx + i) % self.capacity
            newArray[i] = self.ArrayNodes[idx]
        self.ArrayNodes=newArray
        self.capacity=newcap
        self.fIdx=0
        
    def display(self):
        for i in range (self.length):
            idx=(i+self.fIdx)%self.capacity
            print(self.ArrayNodes[idx].data,end=' ')
        print(f"\nlength={self.length}, capacity={self.capacity}, empty={self.isempty()}, full={self.isfull()}")
    
    def dequeue(self):
        if self.isempty():
            return None
        temp=self.ArrayNodes[self.fIdx]
        self.fIdx=(self.fIdx+1)%self.capacity
        self.length-=1
        return temp
    
    def front(self):
        if self.isempty():
            return None
        return self.ArrayNodes[self.fIdx]
#aQueue=ArrayQueue(5)
#aQueue.enqueue(1)
#aQueue.enqueue(2)
#aQueue.enqueue(3)
#aQueue.enqueue(4)
#aQueue.display()

#aQueue.enqueue(5)
#aQueue.enqueue(6)
#aQueue.enqueue(7)
#aQueue.dequeue()
#aQueue.display()