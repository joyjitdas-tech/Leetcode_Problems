
class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:

        INF = float('inf')

        dist = [[INF] * n for _ in range(n)]

        # Distance from a city to itself
        for i in range(n):
            dist[i][i] = 0

        # Build adjacency matrix
        for u, v, w in edges:
            dist[u][v] = w
            dist[v][u] = w

        # Floyd-Warshall
        for via in range(n):
            for i in range(n):
                for j in range(n):
                    dist[i][j] = min(
                        dist[i][j],
                        dist[i][via] + dist[via][j]
                    )

        # Find city with minimum reachable neighbors
        min_count = float('inf')
        answer = -1

        for i in range(n):
            count = 0

            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    count += 1

            if count <= min_count:
                min_count = count
                answer = i

        return answer
