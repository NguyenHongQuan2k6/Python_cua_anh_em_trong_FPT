'''
Graph
Edge list:
    [(A,B), (A,C), (A,D), ...]
    
Adjacency list:
    A: B, C
    B: A, C, D, E
    ...
Adjacency matrix:
    A   B   C   D   E
A   0   1   1   1   0
B   1   0   1   1   1
C   1   1   0   1   0
D   1   1   1   0   1
E   0   1   0   1   0

Applications: find min path
+ logistics
+ networking
+ LLM --> generate sentences
+ design power cables, water tubes, ...


Classification:
- Directed/Undirected Graphs
+ Directed graph: A --> B
- Weighted/Unweighted Graphs:
+ Weighted Graph: A ---3--- B


Traversal:
+ Depth First Search
+ Breadth First Search


Minimum Spanning Tree:
+ Spanning Tree: connects all the vertices in graph and still a tree
+ Total edge weight is minimum

Prim-Jarnik Algorithm
Kruskal's Algorithm


'''
from PriorityQueue import PriorityQueue
from ArrayStack import ArrayStack
from ArrayQueue import ArrayQueue

def dfs(aM, sV):
    '''
    aM: adjacency matrix
    sV: start vertex
    output: array of vertices
    '''
    nV = len(aM)
    aStack = ArrayStack()
    visited = [False for i in range(nV)]
    array = []

    aStack.push(sV)
    visited[sV] = True
    
    print("Depth First Search:")
    while not aStack.isEmpty():
        node = aStack.pop()
        array.append(node.data)
        print(node.data, end='  ')

        for n in range(nV - 1, -1, -1):
            if aM[node.data][n] != 0 and not visited[n]:
                aStack.push(n)
                visited[n] = True
    print()
    return array
    
def bfs(aM, sV):
    nV = len(aM)
    aQueue = ArrayQueue()
    visited = [False for _ in range(nV)]
    array = []
        
    aQueue.enqueue(sV)
    visited[sV] = True
    
    print("Breadth First Search:")
    while not aQueue.isEmpty():
        node = aQueue.dequeue()
        print(node.data, end = '  ')
        array.append(node.data)      
            
        for n in range(nV):
            if aM[node.data][n] != 0 and not visited[n]:
                aQueue.enqueue(n)
                visited[n] = True
    print()
    return array

def Dijkstra(aM, sV):
    nV = len(aM)
    pQ = PriorityQueue()
    visited = [False for _ in range(nV)]
    pNodes = ["" for i in range(nV)] # previous nodes
    shortestDist = [float("Inf") for i in range(nV)]
    
    shortestDist[sV] = 0
    pQ.enqueue([shortestDist[sV], sV])
    
    while not pQ.isEmpty():
#         pQ.disp()
        n = pQ.dequeue().data[1]

        if not visited[n]:
            visited[n] = True

            for neighbor in range(nV):
                weight = aM[n][neighbor]
                if weight > 0 and not visited[neighbor]:
                    newDist = shortestDist[n] + weight
                    if newDist < shortestDist[neighbor]:
                        shortestDist[neighbor] = newDist
                        pNodes[neighbor] = n
                        pQ.enqueue([shortestDist[neighbor], neighbor])
    
    vertices = [i for i in range(nV)]
    return vertices, shortestDist, pNodes

def reconstuctShortestPath(aM, sV, dest):
    '''
    dest: destination
    '''
    path = []
    vertices, shortestDist, pNodes = Dijkstra(aM, sV)
    path.append(dest)
    current = dest
    while current != sV:
        current = pNodes[current]
        path.append(current)
    path = path[::-1]    
    return path, shortestDist[dest]

def Prim_Jarnik(aM, sV):
    nV = len(aM)
    pQ = PriorityQueue()
    visited = [False for _ in range(nV)]
    edges = []
    
    visited[sV] = True
    
    for i in range(nV):
        if aM[sV][i] != 0:
            pQ.enqueue([aM[sV][i], sV, i])
            
    while not pQ.isEmpty():
        bV, eV = pQ.dequeue().data[1:]
        
        if not visited[eV]:
            visited[eV] = True
            edges.append([bV, eV])
            
            for i in range(nV):
                if aM[eV][i] != 0:
                    pQ.enqueue([aM[eV][i], eV, i])
    return edges
            
    
# Adjacency matrix:
aM = [[0,  2,  0,  8,  0,  0],
      [2,  0,  0,  5,  6,  0],
      [0,  0,  0,  0,  9,  3],
      [8,  5,  0,  0,  3,  2],
      [0,  6,  9,  3,  0,  1],
      [0,  0,  3,  2,  1,  0]]

# dfs(aM, 0)
# bfs(aM, 0)
# Dijkstra(aM, 0)
# print(reconstuctShortestPath(aM, 0, 2))
# print(Prim_Jarnik(aM, 0))