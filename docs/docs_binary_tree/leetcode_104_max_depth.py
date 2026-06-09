"""
LeetCode 104 - 二叉树的最大深度（Maximum Depth of Binary Tree）

给定一个二叉树 root，返回其最大深度。最大深度是从根节点到最远叶子节点的
最长路径上的节点数。

示例：root = [3,9,20,null,null,15,7]  ->  3
"""

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一：递归 DFS（最简洁）
# 时间复杂度 O(n)，空间复杂度 O(h)
# ---------------------------------------------------------------------------
def max_depth(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    # 整棵树深度 = 左右子树较深者 + 1（自己这一层）
    return 1 + max(max_depth(root.left), max_depth(root.right))


# ---------------------------------------------------------------------------
# 方法二：BFS 层序遍历（按层计数）
# 时间复杂度 O(n)，空间复杂度 O(n)（队列最宽一层）
# ---------------------------------------------------------------------------
def max_depth_bfs(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    depth = 0
    q = deque([root])
    while q:
        depth += 1                          # 每处理完一层深度 +1
        for _ in range(len(q)):             # 固定取出当前整层
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return depth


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
        ([3, 9, 20, None, None, 15, 7], 3),
        ([], 0),
        ([1], 1),
        ([1, 2, None, 3, None, 4], 4),      # 左斜链
    ]
    for values, expected in cases:
        root = build_tree(values)
        r1 = max_depth(root)
        r2 = max_depth_bfs(root)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {values} -> 递归={r1} BFS={r2}")
