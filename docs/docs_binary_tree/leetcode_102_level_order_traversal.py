"""
LeetCode 102 - 二叉树的层序遍历（Binary Tree Level Order Traversal）

逐层、从左到右返回所有节点值，结果为二维数组。
示例：root = [3,9,20,null,null,15,7]  ->  [[3],[9,20],[15,7]]
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：BFS 队列，按层切分
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    res: List[List[int]] = []
    q = deque([root])
    while q:
        level_size = len(q)              # 冻结当前层节点数
        level = []
        for _ in range(level_size):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res


# ---------------------------------------------------------------------------
# 方法二（次优/另类）：DFS 按深度归档
# 时间 O(n)，空间 O(h) 递归栈
# ---------------------------------------------------------------------------
def level_order_dfs(root: Optional[TreeNode]) -> List[List[int]]:
    res: List[List[int]] = []

    def dfs(node, depth):
        if node is None:
            return
        if depth == len(res):
            res.append([])
        res[depth].append(node.val)
        dfs(node.left, depth + 1)
        dfs(node.right, depth + 1)

    dfs(root, 0)
    return res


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
        ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
        ([1], [[1]]),
        ([], []),
    ]
    for values, expected in cases:
        root = build_tree(values)
        r1 = level_order(root)
        r2 = level_order_dfs(root)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {values} -> BFS={r1} DFS={r2}")
