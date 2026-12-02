from collections import deque

WORLD = [
    "S....",
    ".##..",
    "...#.",
    ".#...",
    "....G",
]

def find_plan():
    start, goal = (0,0), (4,4)
    q, parent = deque([start]), {start: None}
    while q:
        pos = q.popleft()
        if pos == goal:
            plan = []
            while pos is not None:
                plan.append(pos); pos = parent[pos]
            return list(reversed(plan))
        for dr, dc, action in ((-1,0,"UP"),(1,0,"DOWN"),(0,-1,"LEFT"),(0,1,"RIGHT")):
            nxt = (pos[0]+dr, pos[1]+dc)
            r,c = nxt
            if 0 <= r < 5 and 0 <= c < 5 and WORLD[r][c] != "#" and nxt not in parent:
                parent[nxt] = pos; q.append(nxt)
    return []

if __name__ == "__main__":
    plan = find_plan()
    print("Goal-based agent plan:")
    print(" -> ".join(map(str, plan)) if plan else "No route to goal.")
    print("The agent chooses a sequence of actions to reach G.")
