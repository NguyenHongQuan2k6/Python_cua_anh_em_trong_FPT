'''
Edge list
[(A, B), (A, C), (A, D), ...]
Adjacency list
A: B, C, D
B: A, C, D, E
C: A, B, D
D: A, B, C, E
E: B, D
Adjacency matrix (5x5)
    A   B   C   D   E
A   0   1   1   1   0
B   1   0   1   1   1
C   1   1   0   1   0
D   1   1   1   0   1
E   0   1   0   1   0

aM = 
   [[1   1   1   1   0],
   [1   1   1   1   1],
   [1   1   1   1   0],
   [1   1   1   1   1],
   [0   1   0   1   1]]

Applications:
+ find min path (logistics, networking, LLM - generate sentences, design power cables/ water tubes)
Classification:
- directed/ undirected graph: A ---> B (A --- B)
- weighted/ unweighted graphs
+ weighted graph: A --- 3 --- B (A --- B)

traversal:
+ Depth first search - dfs
+ Breadth first search - bfs
'''
from ArrayStack import ArrayStack, Node
def dfs(aM, sV):
    '''
    aM : adjacent matrix
    nV : number of vertices
    sV : start vertex
    output :
    array of the vertices
    '''
    nV = len(aM)
    print(f"nv = {nV}")
    aStack = ArrayStack()
    visited = [False for i in range (nV)]
    print(f"visited = {visited}")
    aStack.push(Node(sV))
    visited[sV] = True
    while not aStack.isEmpty():
        node = aStack.pop()
        print(node.data, end = " ")
        for n in range(nV -1 , -1, -1):
            if aM[node.data][n]!=0 and not visited[n]:
                aStack.push(Node(n))
                visited[n] = True
# Adjacent matrix

aM =    [[0,   1,   1,   0,   0],
         [1,   0,   0,   0,   1],
         [1,   0,   0,   1,   0],
         [0,   0,   1,   0,   1],
         [0,   1,   0,   1,   0]]

dfs(aM, 0)
