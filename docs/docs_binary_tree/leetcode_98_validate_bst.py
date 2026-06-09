"""
LeetCode 98 - 验证二叉搜索树（Validate Binary Search Tree）

判断二叉树是否为合法 BST：左子树全部 < 根 < 右子树全部。
示例：[5,1,4,null,null,3,6] -> False
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优 A）：中序遍历，只记 prev，发现违规立即短路
# 时间 O(n)，空间 O(h)
# ---------------------------------------------------------------------------
def is_valid_bst(root: Optional[TreeNode]) -> bool:
    prev = float('-inf')

    def inorder(node) -> bool:
        nonlocal prev
        if node is None:
            return True
        if not inorder(node.left):
            return False
        if node.val <= prev:
            return False
        prev = node.val
        return inorder(node.right)

    return inorder(root)


# ---------------------------------------------------------------------------
# 方法二（最优 B）：上下界递归
# ---------------------------------------------------------------------------
def is_valid_bst_bounds(root: Optional[TreeNode]) -> bool:
    def check(node, low, high) -> bool:
        if node is None:
            return True
        if not (low < node.val < high):
            return False
        return check(node.left, low, node.val) and \
            check(node.right, node.val, high)

    return check(root, float('-inf'), float('inf'))


# ---------------------------------------------------------------------------
# 方法三（暴力/次优）：中序存数组，再判严格递增
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def is_valid_bst_naive(root: Optional[TreeNode]) -> bool:
    vals: List[int] = []

    def inorder(node):
        if node is None:
            return
        inorder(node.left)
        vals.append(node.val)
        inorder(node.right)

    inorder(root)
    return all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))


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
        ([2, 1, 3], True),
        ([5, 1, 4, None, None, 3, 6], False),
        ([2, 2, 2], False),
        ([], True),
        ([1], True),
    ]
    for values, expected in cases:
        root = build_tree(values)
        r1 = is_valid_bst(root)
        r2 = is_valid_bst_bounds(root)
        r3 = is_valid_bst_naive(root)
        status = "OK" if r1 == r2 == r3 == expected else "FAIL"
        print(f"{status} {values} -> {r1}")
