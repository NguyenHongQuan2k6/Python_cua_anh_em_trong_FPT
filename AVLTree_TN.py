class Node:
    def __init__(self, x):
        self.data = x
        self.left = None
        self.right = None
        
class AVLTree:
    def __init__(self):
        self.root = None
        
    def isEmpty(self):
        return self.root == None
    
    def insert(self, x):
        self.root = self.insert_(x, self.root)
              
    def insert_(self, x, node)->Node:
        if node == None:
            return Node(x)
        if x < node.data: node.left = self.insert_(x, node.left)
        if x > node.data: node.right = self.insert_(x, node.right)
        if x == node.data: print("key exists!\n")        
        return self.balance(node)
    
    def deleteByCopying(self, key):
        self.root = self._deleteByCopying(self.root, key)
        
    def _deleteByCopying(self, node, key)->Node:
        if node is None:
            return None
        
        if key < node.data:
            node.left = self._deleteByCopying(node.left, key)
        elif key > node.data:
            node.right = self._deleteByCopying(node.right, key)
        else:  # found the node
            if node.left is None: 
                return node.right
            elif node.right is None:
                return node.left
            else:
                mostRightNode = self.findMostRight(node.left)
                node.data = mostRightNode.data
                node.left = self._deleteByCopying(node.left, mostRightNode.data)
        return self.balance(node)
    
    def deleteByMerging(self, key):
        self.root = self._deleteByMerging(self.root, key)
        
    def _deleteByMerging(self, node, key):
        if node is None:
            return None
        if key < node.data:
            node.left = self._deleteByMerging(node.left, key)
        elif key > node.data:
            node.right = self._deleteByMerging(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                mostRightNode = self.findMostRight(node.left)
                mostRightNode.right = node.right
                node = node.left
        return self.balance(node)
         
    def balance(self, node)->Node:
        if self.balanceFactor(node) < -1:
            # imbalanced to the left
            if self.balanceFactor(node.left) > 0:
                # left subtree towards the right
                node.left = self.leftRotate(node.left)
            node = self.rightRotate(node)
        elif self.balanceFactor(node) > 1:
            if self.balanceFactor(node.right) < 0:
                node.right = self.rightRotate(node.right)
            node = self.leftRotate(node)
        return node
        
    def balanceFactor(self, node):
        return self.height(node.right) - self.height(node.left)
        
    def height(self, node):
        if node == None: return 0 # -1 if leaves' height = 0
        else: return 1 + max(self.height(node.left), self.height(node.right))
    
    def preOrder(self):
        def preOrder_(node):
            if node is None:
                return
            print(node.data, end = "  ")
            preOrder_(node.left)
            preOrder_(node.right)
        
        if self.isEmpty():
            print("Tree is empty.")
        print("pre order:")
        preOrder_(self.root)
        print('\n')
        
    def postOrder(self):
        def postOrder_(node):
            if node is None:
                return
            postOrder_(node.left)
            postOrder_(node.right)
            print(node.data, end = "  ")

        if self.isEmpty():
            print("Tree is empty.")
        print("post order:")
        postOrder_(self.root)
        print('\n')
        
    def inOrder(self):
        def inOrder_(node):
            if node is None:
                return
            inOrder_(node.left)
            print(node.data, end = "  ")
            inOrder_(node.right)

        if self.isEmpty():
            print("Tree is empty.")
        print("in order:")
        inOrder_(self.root)
        print('\n')
        
    def leftRotate(self, node)->Node:
        a = node.right
        b = a.left
        a.left = node
        node.right = b
        return a
    
    def rightRotate(self, node)->Node:
        a = node.left
        b = a.right 
        a.right = node
        node.left = b
        return a
    
    def findMostRight(self, node)->Node:
        while node.right:
             node = node.right
        return node
                  
avl = AVLTree()

# avl.insert(100)
# avl.insert(50)
# avl.insert(150)
# avl.insert(30)
# avl.insert(70)
 
# print('After Balanced:')
# avl.insert(60)
# avl.inOrder()
# avl.preOrder()

# avl.deleteByCopying(150)
# avl.inOrder()
# avl.preOrder()

avl.insert(100)
avl.insert(50)
avl.insert(150)
avl.insert(120)
avl.insert(170)
avl.insert(160)
avl.insert(30)
avl.insert(70)
avl.insert(40)
avl.insert(60)

avl.deleteByMerging(50)
avl.inOrder()
avl.preOrder()