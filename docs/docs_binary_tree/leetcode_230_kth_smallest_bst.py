"""
LeetCode 230 - 二叉搜索树中第 K 小的元素（Kth Smallest Element in a BST）

BST 中序遍历 = 升序，第 k 小即中序第 k 个节点（k 从 1 计）。
示例：root = [3,1,4,null,2], k = 1 -> 1
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：迭代中序 + 提前终止
# 时间 O(h + k)，空间 O(h)
# ---------------------------------------------------------------------------
def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack = []
    cur = root
    while stack or cur:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right
    return -1


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：中序全存数组取 k-1
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def kth_smallest_naive(root: Optional[TreeNode], k: int) -> int:
    vals: List[int] = []

    def inorder(node):
        if node is None:
            return
        inorder(node.left)
        vals.append(node.val)
        inorder(node.right)

    inorder(root)
    return vals[k - 1]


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
        ([3, 1, 4, None, 2], 1, 1),
        ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
    ]
    for values, k, expected in cases:
        root = build_tree(values)
        r1 = kth_smallest(root, k)
        r2 = kth_smallest_naive(build_tree(values), k)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {values} k={k} -> {r1}")
