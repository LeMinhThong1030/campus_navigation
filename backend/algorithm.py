import heapq

def dijkstra(adj, src):
    V = len(adj)

    # Min-heap storing {distance, vertex}
    pq = []

    # Initialize distances to infinity
    dist = [float('inf')] * V

    # Distance from source to itself is 0
    dist[src] = 0
    heapq.heappush(pq, (0, src))

    while pq:

        d, u = heapq.heappop(pq)

        # Skip outdated entries
        if d > dist[u]:
            continue

        # Traverse adjacent vertices
        for x in adj[u]:
            v = x[0]
            weight = x[1]

            # Update distance if a shorter path is found
            if dist[v] > d + weight:
                dist[v] = d + weight
                heapq.heappush(pq, (dist[v], v))

    return dist


if __name__ == "__main__":
    adj = [
        [[1, 4], [2, 8]],
        [[0, 4], [4, 6], [2, 3]],
        [[0, 8], [3, 2], [1, 3]],
        [[2, 2], [4, 10]],
        [[1, 6], [3, 10]]
    ]

    src = 0

    dist = dijkstra(adj, src)

    print(dist)