import heapq

INF = float("inf")
class Solution:
    def dijkstra(self, graph, start):
        
        distances = {node: INF for node in graph}
        previous = {node: None for node in graph}

        distances[start] = 0
        queue = [(0, start)]

        while queue:
            current, node = heapq.heappop(queue)

            if current > distances[node]:
                continue

            for neighbor, weight in graph[node]:
                new_distance = current + weight

                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = node
                    heapq.heappush(queue, (new_distance, neighbor))

        return distances, previous

    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {node: [] for node in range(1, n + 1)}
        for u, v, t in times:
            graph[u].append((v, t))

        distances, _ = self.dijkstra(graph, k)    # after the loop
        longest = max(distances.values())
        return -1 if longest == INF else longest
