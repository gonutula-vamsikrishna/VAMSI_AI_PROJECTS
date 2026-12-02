import heapq

GRID = [
    "S....",
    ".##..",
    "...#.",
    ".#...",
    "....G",
]
START, GOAL = (0,0), (4,4)

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar():
    rows, cols = len(GRID), len(GRID[0])
    frontier = [(heuristic(START, GOAL), 0, START)]
    came_from, cost = {START: None}, {START: 0}
    while frontier:
        _, g, current = heapq.heappop(frontier)
        if current == GOAL:
            path = []
            while current is not None:
                path.append(current); current = came_from[current]
            return list(reversed(path)), g
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nxt = (current[0]+dr, current[1]+dc)
            r,c = nxt
            if 0 <= r < rows and 0 <= c < cols and GRID[r][c] != "#":
                new_cost = g + 1
                if new_cost < cost.get(nxt, 10**9):
                    cost[nxt], came_from[nxt] = new_cost, current
                    heapq.heappush(frontier, (new_cost+heuristic(nxt, GOAL), new_cost, nxt))
    return [], 0

if __name__ == "__main__":
    path, distance = astar()
    cells = set(path)
    for r, line in enumerate(GRID):
        print("".join("*" if (r,c) in cells and GRID[r][c] not in "SG" else ch for c,ch in enumerate(line)))
    print("Path:", path)
    print("Distance:", distance)
