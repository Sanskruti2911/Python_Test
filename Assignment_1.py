from collections import deque
def dfs(node,adj,visited):
    visited[node]=True
    print(node,end="")
    for neighbour in adj[node]:
        if not visited[neighbour]:
            dfs(neighbour,adj,visited) #recursive call for dfs
#------BFS Function------#
def bfs(adj,queue,visited):
    if not queue: #Base condution for bfs
        return
    node = queue.popleft()
    print(node,end="")
    for neighbour in adj[node]:
        if not visited [neighbour]:
            visited[neighbour]= True
            queue.append[neighbour]
            bfs(adj,queue,visited)
#------Main Function------#
V = int(input("Enter the no.of vertices : "))
E = int(input("Enter the no.of edges : "))
adj = [[] for _ in range(V)]
for _ in range(E):
    u,v = map(int,input().split())
    adj[u].append(v)
    adj[v].append(u)
start = int(input("ENter starting node : "))
visited_dfs= [False]*V
print("DFS Traversal : ")
dfs(start,adj,visited_dfs)
visited_bfs = [fasle]*V
queue = deque()
print("BFS Traversal")
visited_bfs = True
queue.append(start)
bfs(adj,queue,visited_bfs)
        
        
