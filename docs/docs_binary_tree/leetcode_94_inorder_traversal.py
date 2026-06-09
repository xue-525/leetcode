"""
LeetCode 94 - 二叉树的中序遍历（Binary Tree Inorder Traversal）

给定一个二叉树的根节点 root，返回它的中序遍历（左 -> 根 -> 右）。
进阶：递归很简单，你能用迭代（栈）实现吗？

示例：root = [1,null,2,3]  ->  [1,3,2]
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一：递归（最简洁）
# 时间复杂度 O(n)，空间复杂度 O(h)（递归栈，h 为树高）
# ---------------------------------------------------------------------------
def inorder_recursive(root: Optional[TreeNode]) -> List[int]:
    res = []

    def dfs(node):
        if node is None:
            return
        dfs(node.left)          # 左
        res.append(node.val)    # 根
        dfs(node.right)         # 右

    dfs(root)
    return res


# ---------------------------------------------------------------------------
# 方法二：迭代（显式栈，进阶要求）
# 时间复杂度 O(n)，空间复杂度 O(h)
# ---------------------------------------------------------------------------
def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    res = []
    stack = []
    curr = root
    while curr or stack:
        while curr:                 # 一路向左压栈
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()          # 弹出最左节点 = 当前最小未访问
        res.append(curr.val)        # 访问根
        curr = curr.right           # 转向右子树
    return res


def build_tree(values):
    """按层序（LeetCode 数组形式，None 占位）构建二叉树。"""
    if not values:
        return None
    from collections import deque
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    cases = [
        ([1, None, 2, 3], [1, 3, 2]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3, 4, 5, 6, 7], [4, 2, 5, 1, 6, 3, 7]),
    ]
    for values, expected in cases:
        root = build_tree(values)
        r1 = inorder_recursive(root)
        r2 = inorder_iterative(root)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {values} -> 递归={r1} 迭代={r2}")
