"""
LeetCode 207 - 课程表（Course Schedule）

prerequisites[i]=[a,b] 表示学 a 前先学 b（边 b->a）。
能修完所有课 <=> 有向图无环 <=> 存在拓扑排序。
"""

from collections import defaultdict, deque
from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优 A）：Kahn 算法（BFS 拓扑排序）
# 时间 O(V+E)，空间 O(V+E)
# ---------------------------------------------------------------------------
def can_finish(numCourses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    indegree = [0] * numCourses
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a] += 1

    q = deque([i for i in range(numCourses) if indegree[i] == 0])
    learned = 0
    while q:
        node = q.popleft()
        learned += 1
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return learned == numCourses


# ---------------------------------------------------------------------------
# 方法二（最优 B）：DFS 三色标记
# ---------------------------------------------------------------------------
def can_finish_dfs(numCourses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    for a, b in prerequisites:
        graph[b].append(a)
    state = [0] * numCourses

    def dfs(node) -> bool:
        if state[node] == 1:
            return False
        if state[node] == 2:
            return True
        state[node] = 1
        for nxt in graph[node]:
            if not dfs(nxt):
                return False
        state[node] = 2
        return True

    return all(dfs(i) for i in range(numCourses))


# ---------------------------------------------------------------------------
# 方法三（暴力/次优）：DFS 无记忆化判环
# 最坏指数级
# ---------------------------------------------------------------------------
def can_finish_naive(numCourses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    for a, b in prerequisites:
        graph[b].append(a)

    def has_cycle(node, path) -> bool:
        if node in path:
            return True
        path.add(node)
        for nxt in graph[node]:
            if has_cycle(nxt, path):
                return True
        path.remove(node)
        return False

    for start in range(numCourses):
        if has_cycle(start, set()):
            return False
    return True


if __name__ == "__main__":
    cases = [
        (2, [[1, 0]], True),
        (2, [[1, 0], [0, 1]], False),
        (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
        (3, [[0, 1], [1, 2], [2, 0]], False),
        (1, [], True),
    ]
    for n, pre, expected in cases:
        r1 = can_finish(n, pre)
        r2 = can_finish_dfs(n, pre)
        r3 = can_finish_naive(n, pre)
        status = "OK" if r1 == r2 == r3 == expected else "FAIL"
        print(f"{status} n={n} pre={pre} -> {r1}")
