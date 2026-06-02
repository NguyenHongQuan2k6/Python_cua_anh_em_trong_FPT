class Node:
    def __init__(self,x):
        self.data=x
        self.left=None
        self.right=None

class BinarySearchTree:
    def __init__(self):
        self.root=None
        
    def isempty(self):
        return self.root==None
    
    def insert(self, x):
        newNode = Node(x)
        if self.isempty():
            self.root = newNode
            return
        current = self.root
        while True:
            if x < current.data:
                if current.left is None:
                    current.left = newNode
                    break
                current = current.left
            elif x > current.data:
                if current.right is None:
                    current.right = newNode
                    break
                current = current.right
            else:
                break
  
    def preorder(self):
        def preorder_(node):
            if node is None:
                return
            print(node.data,end=' ')
            preorder_(node.left)
            preorder_(node.right)
        if self.isempty():
            print('Empty')
        preorder_(self.root)
        print()
        
    def inorder(self):
        def inorder_(node):
            if node is None:
                return
            inorder_(node.left)
            print(node.data, end=' ')
            inorder_(node.right)
        if self.isempty():
            print('Empty')
        inorder_(self.root)
        print()
        
    def postorder(self):
        def postorder_(node):
            if node is None:
                return
            postorder_(node.left)
            postorder_(node.right)
            print(node.data, end=' ')
        if self.isempty():
            print('Empty')
        postorder_(self.root)
        print()
    
    def insertRec(self,x):
        def insertRec_(node):
            if node is None:
                return Node(x)
            if x<node.data:
                node.left=insertRec_(node.left)
            if x>node.data:
                node.right=insertRec_(node.right)
            if x==node.data:
                return node
            return node
        self.root=insertRec_(self.root)
        
    def height(self,node):
        if node is None:
            return 0
        else:
            return 1 + max(self.height(node.left),self.height(node.right))
                       
    def search(self,key):
        def searchRec_(node):
            if node is None or key==node.data:
                return node
            if key < node.data:
                return searchRec_(node.left)
            else:
                return searchRec_(node.right)
        return searchRec_(self.root)
    
    def findMostright(self,node):
        while node.right is not None:
            node=node.right
        return node
    
    def deleteCopy(self,key,node):
        if node is None:
            return None
        if key > node.data:
            node.right = self.deleteCopy(key,node.right)
        elif key < node.data:
            node.left = self.deleteCopy(key,node.left)
        else:
            if node.right==None:
                return node.left
            if node.left==None:
                return node.right
            mostRightnode=self.findMostright(node.left)
            node.data=mostRightnode.data
            node.left=self.deleteCopy(mostRightnode.data,node.left)
        return node
    
    def delete(self,key):
        self.root=self.deleteCopy(key,self.root)
    
    def deleteMerge(self,key):
        self.root=self.deleteMerge_(key,self.root)
        
    def deleteMerge_(self,key,node):
        if node is None:
            return Node
        if key < node.data:
            node.left=self.deleteMerge_(key,node.left)
        elif key > node.data:
            node.right=self.deleteMerge_(key,node.right)
        else:
            if node.left is None:
                node=node.right
                return node
            if node.right is None:
                node=node.left
                return node
            mostRightnode=self.findMostright(node.left)
            mostRightnode.right=node.right
            node=node.left
        return node
bsTree=BinarySearchTree()
bsTree.insert(100)
bsTree.insert(50)
bsTree.insert(150)
bsTree.insert(20)
bsTree.insert(70)
bsTree.insert(60)
bsTree.insert(80)
bsTree.insert(120)
bsTree.insert(170)
bsTree.preorder()
bsTree.inorder()
bsTree.postorder()
print('------------------------------')
bsTree.insertRec(100)
bsTree.insertRec(50)
bsTree.insertRec(150)
bsTree.insertRec(20)
bsTree.insertRec(70)
bsTree.insertRec(60)
bsTree.insertRec(80)
bsTree.insertRec(120)
bsTree.insertRec(170)
bsTree.preorder()
bsTree.inorder()
bsTree.postorder()

print(bsTree.height(bsTree.root))
node=bsTree.search(100)
if node:
    print(node.data)
else: print('Not found')
print('------------------------------')
bsTree.delete(70)
bsTree.preorder()
bsTree.inorder()
bsTree.postorder()
print('------------------------------')
bsTree.deleteMerge(100)
bsTree.preorder()
bsTree.inorder()
bsTree.postorder()
