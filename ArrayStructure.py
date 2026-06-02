class Node:
    def __init__(self, x):
        self.data=x
        
class ArrayStructure:
    def __init__(self, cap=5):
        self.capacity=cap
        self.length=0
        self.arraynodes=[''] * cap
        
    def isempty(self):
        return self.length==0
    
    def isfull(self):
        return self.capacity==self.length
    
    def insertlast(self,x):
        if self.isfull():
            self.increasecap()
        self.arraynodes[self.length]=Node(x)
        self.length += 1
    
    def insertfirst(self,x):
        if self.isfull():
            self.increasecap()
        for i in range(self.length,0,-1):
            self.arraynodes[i]=self.arraynodes[i-1]
        self.arraynodes[0]=Node(x)
        self.length+=1
        
    def display(self):
        for i in range (self.length):
            print(self.arraynodes[i].data,end=' ')
        return f"\nlength={self.length}, capacity={self.capacity}, empty={self.isempty()}, full={self.isfull()}"
        
    def increasecap(self):
        newcap=int(1.5*self.capacity)
        newarray=['']*newcap
        for i in range(self.length):
            newarray[i]= self.arraynodes[i]
        self.arraynodes=newarray
        self.capacity=newcap
        
    def deletelast(self):
        if self.isempty():
            print('Nothing to delete')
        lastnode=self.arraynodes[self.length-1]
        self.length-=1
    
    def deletefirst(self):
        if self.isempty():
            print('Nothing to delete')
        firstnode=self.arraynodes[0]
        for i in range (1,self.length):
            self.arraynodes[i-1]=self.arraynodes[i]
        self.arraynodes[self.length-1]=''
        self.length-=1
    
    def insertat(self,place,x):
        if place<0 or place>self.length:
            print('Error')
        if self.isfull():
            self.increasecap()
        for i in range(self.length,place,-1):
            self.arraynodes[i]=self.arraynodes[i-1]
        self.arraynodes[place]=Node(x)
        self.length+=1
            
            
    def deleteat(self,place):
        if place<0 or place>self.length:
            print('Error')
        if self.isempty():
            print('Nothing to delete')
        for i in range(place+1,self.length):
            self.arraynodes[i-1] = self.arraynodes[i]   
        self.arraynodes[self.length-1]
        self.length-=1

aStruct=ArrayStructure()

aStruct.insertlast(5)
aStruct.insertlast(3)
aStruct.insertlast(2)
print(aStruct.display())

aStruct.insertfirst(4)
aStruct.insertfirst(9)
print(aStruct.display())

aStruct.deletelast()
print(aStruct.display())

aStruct.deletefirst()
print(aStruct.display())

aStruct.insertat(2,8)
print(aStruct.display())

aStruct.deleteat(2)
print(aStruct.display())
