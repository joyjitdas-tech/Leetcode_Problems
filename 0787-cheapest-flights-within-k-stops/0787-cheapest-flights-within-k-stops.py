
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:

        distance = [float("inf")] * n
        distance[src] = 0

        for _ in range(k + 1):
            temp = distance.copy()

            for u, v, price in flights:
                if distance[u] != float("inf"):
                    temp[v] = min(temp[v], distance[u] + price)

            distance = temp

        return distance[dst] if distance[dst] != float("inf") else -1
