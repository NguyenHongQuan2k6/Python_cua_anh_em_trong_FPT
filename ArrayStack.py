class Node:
    def __init__(self,x):
        self.data=x

class ArrayStack:
    
    def __init__ (self,cap=5):
        self.capacity=cap
        self.length=0
        self.arraynodes=['']*cap
        
    def isempty(self):
        return self.length==0
    
    def isfull(self):
        return self.capacity==self.length
    
    def increasecap(self):
        newcap=int(1.5*self.capacity)
        newarray=['']*newcap
        for i in range(self.length):
            newarray[i]= self.arraynodes[i]
        self.arraynodes=newarray
        self.capacity=newcap
    
    def push(self,x):#insertlast
        if self.isfull():
            self.increasecap()
        self.arraynodes[self.length]=Node(x)
        self.length += 1
    
    def pop(self):
        if self.isempty():
            print("Array is empty, cannot delete last")
            return None
        self.length -= 1
        return self.arraynodes[self.length]
    
    def display(self):
        if self.isempty():
            print('Empty')
            return
        for i in range (self.length):
            print(self.arraynodes[i].data,end=' ')
        print(f"\nlength={self.length}, capacity={self.capacity}, empty={self.isempty()}, full={self.isfull()}")
    
aStack=ArrayStack()
aStack.push(4)
aStack.push(3)
aStack.push(2)
aStack.push(1)
aStack.push(0)
aStack.display()
aStack.pop()
aStack.display()