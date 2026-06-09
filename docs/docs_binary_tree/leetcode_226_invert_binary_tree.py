"""
LeetCode 226 - 翻转二叉树（Invert Binary Tree）

给你一棵二叉树的根节点 root，翻转这棵二叉树（每个节点的左右子树互换），
并返回其根节点。

示例：root = [4,2,7,1,3,6,9]  ->  [4,7,2,9,6,3,1]
"""

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 最优解：递归（后序/先序均可，交换左右子树）
# 时间复杂度 O(n)，空间复杂度 O(h)
# ---------------------------------------------------------------------------
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root is None:
        return None
    # 先递归翻转左右子树，再交换（先序交换后递归也可）
    left = invert_tree(root.left)
    right = invert_tree(root.right)
    root.left, root.right = right, left
    return root


# ---------------------------------------------------------------------------
# 对照解：BFS 迭代，逐层交换左右孩子
# ---------------------------------------------------------------------------
def invert_tree_bfs(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root is None:
        return None
    q = deque([root])
    while q:
        node = q.popleft()
        node.left, node.right = node.right, node.left   # 交换
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return root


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


def level_order(root):
    """返回紧凑层序（去掉末尾多余 None）便于比较。"""
    if root is None:
        return []
    res, q = [], deque([root])
    while q:
        node = q.popleft()
        if node:
            res.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            res.append(None)
    while res and res[-1] is None:
        res.pop()
    return res


if __name__ == "__main__":
    cases = [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 1, 3], [2, 3, 1]),
        ([], []),
        ([1], [1]),
    ]
    for values, expected in cases:
        r1 = level_order(invert_tree(build_tree(values)))
        r2 = level_order(invert_tree_bfs(build_tree(values)))
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {values} -> 递归={r1} BFS={r2}")
