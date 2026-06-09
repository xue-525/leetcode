"""
LeetCode 543 - 二叉树的直径（Diameter of Binary Tree）

给你一棵二叉树的根节点 root，返回该树的直径。
二叉树的直径是任意两个节点之间最长路径的长度（边数）。这条路径可能穿过也
可能不穿过根节点。

示例：root = [1,2,3,4,5]  ->  3（路径 4-2-1-3 或 5-2-1-3，共 3 条边）
"""

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 最优解：后序 DFS，在求高度的同时更新最长直径
# 时间复杂度 O(n)，空间复杂度 O(h)
# ---------------------------------------------------------------------------
def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    diameter = 0

    def depth(node: Optional[TreeNode]) -> int:
        nonlocal diameter
        if node is None:
            return 0
        left = depth(node.left)         # 左子树高度
        right = depth(node.right)       # 右子树高度
        # 经过当前节点的最长路径 = 左高 + 右高（边数）
        diameter = max(diameter, left + right)
        return 1 + max(left, right)     # 返回以 node 为根的高度

    depth(root)
    return diameter


def build_tree(values):
    from collections import deque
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
        ([1, 2, 3, 4, 5], 3),
        ([1, 2], 1),
        ([], 0),
        ([1], 0),
        ([1, 2, 3, 4, None, None, 5, 6, None, None, 7], 6),  # 路径 6-4-2-1-3-5-7
    ]
    for values, expected in cases:
        root = build_tree(values)
        got = diameter_of_binary_tree(root)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {values} -> {got}")
