from __future__ import annotations

from collections import deque
import heapq
import json
from pathlib import Path


from typing import Dict

Graph = Dict[str, Dict[str, int]]


def load_graph(path: str) -> Graph:
    """Load a weighted graph from a JSON file."""

    with open(path, "r", encoding="utf-8") as file:
        graph = json.load(file)

    if not isinstance(graph, dict):
        raise ValueError("Graph must be a dictionary")

    for neighbors in graph.values():

        if not isinstance(neighbors, dict):
            raise ValueError("Neighbors must be dictionaries")

        for weight in neighbors.values():

            if not isinstance(weight, int):
                raise ValueError("Weights must be integers")

            if weight <= 0:
                raise ValueError("Weights must be positive")

    return graph


def get_neighbors(graph: Graph, node: str) -> dict[str, int]:
    """Return the neighbors and weights for node."""

    return graph.get(node, {})


def bfs_order(graph: Graph, start: str) -> list[str]:
    """Return nodes in breadth-first traversal order."""

    if start not in graph:
        return []

    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def dijkstra_distances(graph: Graph, start: str) -> dict[str, float]:
    """Return shortest distances from start to every reachable node."""

    if start not in graph:
        return {}

    for neighbors in graph.values():
        for weight in neighbors.values():
            if weight <= 0:
                raise ValueError("Weights must be positive")

    distances = {start: 0}
    heap = [(0, start)]

    while heap:
        current_distance, current_node = heapq.heappop(heap)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():

            new_distance = current_distance + weight

            if (
                neighbor not in distances
                or new_distance < distances[neighbor]
            ):
                distances[neighbor] = new_distance
                heapq.heappush(
                    heap,
                    (new_distance, neighbor),
                )

    return distances


def shortest_path(
    graph: Graph,
    start: str,
    target: str,
) -> list[str]:
    """Return the shortest path from start to target."""

    if start not in graph or target not in graph:
        return []

    if start == target:
        return [start]

    heap = [(0, start)]
    distances = {start: 0}
    previous: dict[str, str] = {}

    while heap:
        current_distance, current_node = heapq.heappop(heap)

        if current_node == target:
            break

        for neighbor, weight in graph[current_node].items():

            if weight <= 0:
                raise ValueError("Weights must be positive")

            new_distance = current_distance + weight

            if (
                neighbor not in distances
                or new_distance < distances[neighbor]
            ):
                distances[neighbor] = new_distance
                previous[neighbor] = current_node

                heapq.heappush(
                    heap,
                    (new_distance, neighbor),
                )

    if target not in distances:
        return []

    path = []
    current = target

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return path


def demo() -> None:
    """Print a short demonstration of your project."""

    graph = load_graph("data/map.json")

    print("Festival Pathfinder Demo")
    print()

    print(f"Locations loaded: {len(graph)}")
    print()

    start = "Gate"
    target = "Game Booth"

    print(f"BFS from {start}:")
    print(bfs_order(graph, start))
    print()

    print(f"Shortest distances from {start}:")
    print(dijkstra_distances(graph, start))
    print()

    print(f"Shortest path from {start} to {target}:")
    print(shortest_path(graph, start, target))


if __name__ == "__main__":
    demo()