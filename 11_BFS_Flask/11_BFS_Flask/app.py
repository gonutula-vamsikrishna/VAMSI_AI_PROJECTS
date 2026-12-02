from flask import Flask, request, render_template_string
from collections import deque

app = Flask(__name__)
GRAPH = {"A":["B","C"], "B":["D","E"], "C":["F"], "D":["G"], "E":["G"], "F":["G"], "G":[]}
PAGE = """
<!doctype html><title>BFS Path Finder</title>
<h1>BFS Path Finder</h1>
<form method="post">
<label>Start <input name="start" value="{{start}}"></label>
<label>Goal <input name="goal" value="{{goal}}"></label>
<button>Find path</button>
</form>
{% if result %}<h2>{{result}}</h2>{% endif %}
<p>Sample graph nodes: A, B, C, D, E, F, G</p>
"""

def bfs(start, goal):
    if start not in GRAPH or goal not in GRAPH: return None
    q, parent = deque([start]), {start: None}
    while q:
        node = q.popleft()
        if node == goal:
            path = []
            while node is not None:
                path.append(node); node = parent[node]
            return list(reversed(path))
        for nxt in GRAPH[node]:
            if nxt not in parent:
                parent[nxt] = node; q.append(nxt)
    return None

@app.route("/", methods=["GET", "POST"])
def home():
    start = request.form.get("start", "A").upper()
    goal = request.form.get("goal", "G").upper()
    path = bfs(start, goal) if request.method == "POST" else None
    result = (" -> ".join(path) if path else "No path found / invalid node") if request.method == "POST" else ""
    return render_template_string(PAGE, start=start, goal=goal, result=result)

if __name__ == "__main__":
    app.run(debug=True)
