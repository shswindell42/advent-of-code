
from collections import defaultdict
from sys import maxsize


connections = [
    '7-8',
    '6-9,8',
    '1-4,6',
    '5-7,6,2',
    '9-2,4',
    '3-1',
    '8-3',
]

with open("day6.txt", "r") as f:
    connections = [
        line.strip()
        for line in f.readlines()
    ]

graph = defaultdict(list)

for connection in connections:
    node, edges_raw = connection.split('-')
    edges = [
        int(e)
        for e in edges_raw.split(',')
    ]

    graph[int(node)].extend(edges)
    for edge in edges:
        graph[int(edge)].append(int(node))


# print(f"Graph has {len(graph.keys())} nodes")

print("===PART 1===")
# try the floyd algorithm
# the middle node should have the lowest max distance across all nodes
# this is a O(n^3) algorithm... so it's slow
node_count = len(graph.keys())
node_list = sorted(graph.keys())

dist = []
for i in range(node_count):
    adjacent = []
    for i in range(node_count):
        adjacent.append(maxsize)
    dist.append(adjacent)

# set connected nodes to 1
for node in graph:
    for edge_node in graph[node]:
        dist[node_list.index(node)][node_list.index(edge_node)] = 1
        # dist[edge_node][node] = 1 # bi-directional graph

    # distance to self is 0
    dist[node_list.index(node)][node_list.index(node)] = 0

for k in range(node_count):
    for i in range(node_count):
        for j in range(node_count):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])


# now find the correct row (node) with the lowest max connectivity (the middle node will be evenly spaced)
min_index = -1
min_dist_over_nodes = maxsize
for i in range(node_count):
    max_dist = max(dist[i])
    if min_dist_over_nodes > max_dist:
        min_dist_over_nodes = max_dist
        min_index = i

print(node_list[min_index])


