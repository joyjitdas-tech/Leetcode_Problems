
import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:

        adj = [[] for _ in range(n)]

        for u, v, price in flights:
            adj[u].append((v, price))

        pq = [(0, 0, src)]  # dist, stop, node

        distance = [[float('inf')] * n for _ in range(k + 2)]
        distance[0][src] = 0

        while pq:
            dist, stop, node = heapq.heappop(pq)

            if node == dst:
                return dist

            if stop == k + 1:
                continue

            for neighbour, price in adj[node]:
                new_dist = dist + price
                new_stop = stop + 1

                if new_dist < distance[new_stop][neighbour]:
                    distance[new_stop][neighbour] = new_dist
                    heapq.heappush(pq, (new_dist, new_stop, neighbour))

        return -1
