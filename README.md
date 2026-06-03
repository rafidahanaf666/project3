# Project 3: Pathfinder

## Map Theme

This project models a festival navigation system using a weighted undirected graph.

Visitors can use the graph to explore different festival locations and find the shortest route between them.

## Map Picture

![Project map](assets/map.png)

## How the Graph Works

### Nodes

Each node represents a location in the festival:

- Gate
- Food Court
- Main Stage
- Rest Area
- First Aid
- Game Booth

### Edges

Each edge represents a walkable path between two festival locations.

Because the graph is undirected, every path can be traveled in both directions.

### Weights

Each weight represents the walking time in minutes between locations.

## Features Implemented

- [x] Load graph from JSON
- [x] Get neighbors
- [x] BFS traversal
- [x] Dijkstra shortest distances
- [x] Shortest path reconstruction
- [x] Demo function
- [x] Extra tests
- [x] Stretch feature: Additional edge-case testing

## How to Run

Run the project with:

```bash
python src/project.py
```

## How to Test

Run the tests with:

```bash
pytest -q
```

## Complexity

### BFS

Time:

```text
O(V + E)
```

Space:

```text
O(V)
```

Explanation:

BFS visits each node at most once and examines each edge at most once. The queue and visited set store at most V nodes.

### Dijkstra

Time:

```text
O((V + E) log V)
```

Space:

```text
O(V)
```

Explanation:

Dijkstra's algorithm uses a priority queue (`heapq`). Heap operations require O(log V) time, resulting in O((V + E) log V) overall complexity.

### Shortest Path Reconstruction

Time:

```text
O(P)
```

Space:

```text
O(P)
```

Explanation:

The path is rebuilt by following the previous-node links from the target back to the start. P is the number of nodes in the returned path.

## Edge Cases

- [x] Empty graph
- [x] Missing start node
- [x] Missing target node
- [x] Start equals target
- [x] Unreachable target
- [x] Graph with a cycle
- [x] Graph with one node
- [x] Disconnected graph
- [x] Multiple possible paths
- [x] Zero weight rejected
- [x] Negative weight rejected

Add notes about edge cases here:

The program safely handles missing nodes and unreachable destinations by returning empty results. Invalid weights such as zero or negative values raise ValueError. Cycles do not cause infinite loops because BFS and Dijkstra track visited nodes and distances.

## Known Limitations

- Only supports undirected graphs.
- Does not support negative edge weights.
- Does not provide a graphical user interface.
- When multiple shortest paths have the same cost, only one valid shortest path is returned.

## Assistance & Sources

### AI Used?

Yes

### What AI Helped With

AI helped with:

- Explaining Dijkstra's algorithm
- Reviewing BFS logic
- Suggesting edge cases
- Improving README wording
- Debugging project structure issues

### Other Sources

- Course lecture notes
- Python documentation for:
  - collections.deque
  - heapq
  - json

No other outside sources used.