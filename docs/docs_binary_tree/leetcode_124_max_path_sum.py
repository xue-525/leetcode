"""
LeetCode 124 - 二叉树中的最大路径和（Binary Tree Maximum Path Sum）

路径为任意相邻节点序列（不必过根），求最大节点值之和。
后序 DFS：返回单边最大贡献，全局更新"拐弯"路径和。
示例：[-10,9,20,null,null,15,7] -> 42 （15->20->7）
"""

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：一趟后序 DFS
# 时间 O(n)，空间 O(h)
# ---------------------------------------------------------------------------
def max_path_sum(root: Optional[TreeNode]) -> int:
    best = float('-inf')

    def gain(node):
        nonlocal best
        if node is None:
            return 0
        left = max(gain(node.left), 0)
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)
        return node.val + max(left, right)

    gain(root)
    return best


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：枚举拐点 + 重复求单边
# 时间 O(n^2)，空间 O(h)
# ---------------------------------------------------------------------------
def max_path_sum_naive(root: Optional[TreeNode]) -> int:
    best = float('-inf')

    def max_single(node):
        if node is None:
            return 0
        left = max(max_single(node.left), 0)
        right = max(max_single(node.right), 0)
        return node.val + max(left, right)

    def visit(node):
        nonlocal best
        if node is None:
            return
        left = max(max_single(node.left), 0)
        right = max(max_single(node.right), 0)
        best = max(best, node.val + left + right)
        visit(node.left)
        visit(node.right)

    visit(root)
    return best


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
        ([1, 2, 3], 6),
        ([-10, 9, 20, None, None, 15, 7], 42),
        ([-3], -3),
        ([2, -1], 2),
    ]
    for values, expected in cases:
        r1 = max_path_sum(build_tree(values))
        r2 = max_path_sum_naive(build_tree(values))
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {values} -> 最优={r1} 暴力={r2}")
