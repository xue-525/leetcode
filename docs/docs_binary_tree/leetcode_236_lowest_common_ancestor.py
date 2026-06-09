"""
LeetCode 236 - 二叉树的最近公共祖先（Lowest Common Ancestor of a Binary Tree）

后序 DFS：每个节点汇报子树里是否含 p/q，左右都命中处即 LCA。
示例：root=[3,5,1,6,2,0,8,null,null,7,4], p=5,q=1 -> 3
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：一趟后序 DFS
# 时间 O(n)，空间 O(h)
# ---------------------------------------------------------------------------
def lowest_common_ancestor(root, p, q):
    def dfs(node):
        if node is None or node is p or node is q:
            return node
        left = dfs(node.left)
        right = dfs(node.right)
        if left and right:
            return node
        return left or right

    return dfs(root)


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：求两条根->节点路径再比对
# 时间 O(n)，空间 O(h)（两条路径 + 两趟 DFS，常数更大）
# ---------------------------------------------------------------------------
def lca_naive(root, p, q):
    def find_path(node, target, path) -> bool:
        if node is None:
            return False
        path.append(node)
        if node is target:
            return True
        if find_path(node.left, target, path) or \
           find_path(node.right, target, path):
            return True
        path.pop()
        return False

    path_p: List = []
    path_q: List = []
    find_path(root, p, path_p)
    find_path(root, q, path_q)
    lca = None
    for a, b in zip(path_p, path_q):
        if a is b:
            lca = a
        else:
            break
    return lca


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


def find(node, val):
    if node is None:
        return None
    if node.val == val:
        return node
    return find(node.left, val) or find(node.right, val)


if __name__ == "__main__":
    vals = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
    cases = [(5, 1, 3), (5, 4, 5), (6, 4, 5)]
    for pv, qv, expected in cases:
        root = build_tree(vals)
        p, q = find(root, pv), find(root, qv)
        r1 = lowest_common_ancestor(root, p, q).val
        r2 = lca_naive(root, p, q).val
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} p={pv} q={qv} -> {r1}")
