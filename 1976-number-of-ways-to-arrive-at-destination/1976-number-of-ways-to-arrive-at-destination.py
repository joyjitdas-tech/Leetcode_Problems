
import heapq

class Solution:
    def countPaths(self, n: int, roads: list[list[int]]) -> int:
        MOD = 10**9 + 7

        adj_list = [[] for _ in range(n)]

        for u, v, w in roads:
            adj_list[u].append([v, w])
            adj_list[v].append([u, w])

        pr_q = [(0, 0)]

        ways = [0] * n
        distance = [float("inf")] * n

        distance[0] = 0
        ways[0] = 1

        while pr_q:
            dist, node = heapq.heappop(pr_q)

            if dist > distance[node]:
                continue

            for adjnode, weight in adj_list[node]:
                new_dist = dist + weight

                if new_dist < distance[adjnode]:
                    distance[adjnode] = new_dist
                    heapq.heappush(pr_q, (new_dist, adjnode))

                    ways[adjnode] = ways[node]

                elif new_dist == distance[adjnode]:
                    ways[adjnode] = (ways[adjnode] + ways[node]) % MOD

        return ways[n-1]
