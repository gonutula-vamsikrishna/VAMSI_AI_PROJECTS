from collections import deque
import heapq

GRAPH = {
    "A": {"B": 1, "C": 4},
    "B": {"D": 2, "E": 5},
    "C": {"F": 2},
    "D": {"G": 3},
    "E": {"G": 1},
    "F": {"G": 2},
    "G": {}
}

def reconstruct(parent, goal):
    path = []
    while goal is not None:
        path.append(goal)
        goal = parent[goal]
    return list(reversed(path))

def bfs(start, goal):
    queue = deque([start])
    parent = {start: None}
    while queue:
        node = queue.popleft()
        if node == goal:
            return reconstruct(parent, goal)
        for nxt in GRAPH[node]:
            if nxt not in parent:
                parent[nxt] = node
                queue.append(nxt)
    return None

def uniform_cost(start, goal):
    heap = [(0, start)]
    parent, cost = {start: None}, {start: 0}
    while heap:
        current_cost, node = heapq.heappop(heap)
        if current_cost != cost[node]:
            continue
        if node == goal:
            return reconstruct(parent, goal), current_cost
        for nxt, weight in GRAPH[node].items():
            new_cost = current_cost + weight
            if new_cost < cost.get(nxt, float("inf")):
                cost[nxt], parent[nxt] = new_cost, node
                heapq.heappush(heap, (new_cost, nxt))
    return None, None

if __name__ == "__main__":
    start, goal = "A", "G"
    print("AI Practical 9: Search Algorithms")
    print("BFS path:", " -> ".join(bfs(start, goal)))
    path, cost = uniform_cost(start, goal)
    print("Uniform Cost path:", " -> ".join(path), "| total cost:", cost)
