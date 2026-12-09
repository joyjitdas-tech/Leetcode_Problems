class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        v = len(graph)
        adj_list = [[] for _ in range(v)]
        for node in range(0,v):
            for adj_node in graph[node]:
                adj_list[adj_node].append(node)

        queue = deque()

        indegree = [0 for _ in range(v)]
        for node in range(len(adj_list)):
            for adjNode in adj_list[node]:
                indegree[adjNode] +=1
        
        for i in range(0,v):
            if indegree[i] == 0:
                queue.append(i)
        
        res = []
        while queue:
            node = queue.popleft()
            res.append(node)
            for adjNode in adj_list[node]:
                indegree[adjNode] -=1
                if indegree[adjNode] == 0:
                    queue.append(adjNode)
        return sorted(res)