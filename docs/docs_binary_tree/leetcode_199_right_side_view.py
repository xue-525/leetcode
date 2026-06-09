"""
LeetCode 199 - 二叉树的右视图（Binary Tree Right Side View）

返回从右侧看每一层最右的节点值。
示例：root = [1,2,3,null,5,null,4] -> [1,3,4]
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优 A）：BFS 每层只取最后一个
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def right_side_view(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    res: List[int] = []
    q = deque([root])
    while q:
        level_size = len(q)
        for i in range(level_size):
            node = q.popleft()
            if i == level_size - 1:
                res.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return res


# ---------------------------------------------------------------------------
# 方法二（最优 B）：DFS 先右后左，每层首达即记
# 时间 O(n)，空间 O(h)
# ---------------------------------------------------------------------------
def right_side_view_dfs(root: Optional[TreeNode]) -> List[int]:
    res: List[int] = []

    def dfs(node, depth):
        if node is None:
            return
        if depth == len(res):
            res.append(node.val)
        dfs(node.right, depth + 1)
        dfs(node.left, depth + 1)

    dfs(root, 0)
    return res


# ---------------------------------------------------------------------------
# 方法三（暴力/次优）：完整层序后每层取末尾
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def right_side_view_naive(root: Optional[TreeNode]) -> List[int]:
    if root is None:
        return []
    levels: List[List[int]] = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        levels.append(level)
    return [level[-1] for level in levels]


def build_tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i]); q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i]); q.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    cases = [
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, 2, 3, 4], [1, 3, 4]),
        ([], []),
        ([1], [1]),
    ]
    for values, expected in cases:
        r1 = right_side_view(build_tree(values))
        r2 = right_side_view_dfs(build_tree(values))
        r3 = right_side_view_naive(build_tree(values))
        status = "OK" if r1 == r2 == r3 == expected else "FAIL"
        print(f"{status} {values} -> {r1}")
