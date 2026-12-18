def sum_of_distances(n, edges):
    graph = [[] for _ in range(n)]

    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    subtree_size = [1] * n
    answer = [0] * n

    def build_subtrees(node, parent):
        for child in graph[node]:
            if child == parent:
                continue

            build_subtrees(child, node)
            subtree_size[node] += subtree_size[child]
            answer[node] += answer[child] + subtree_size[child]

    def reroot(node, parent):
        for child in graph[node]:
            if child == parent:
                continue

            # Moving the root across this edge makes distances to the
            # child's subtree one smaller and all other distances one larger.
            answer[child] = answer[node] + n - 2 * subtree_size[child]
            reroot(child, node)

    build_subtrees(0, -1)
    reroot(0, -1)

    return answer