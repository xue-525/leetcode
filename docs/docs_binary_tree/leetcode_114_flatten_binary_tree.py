"""
LeetCode 114 - 二叉树展开为链表（Flatten Binary Tree to Linked List）

原地按前序顺序展开为只用 right 指针的链表，left 全部置 None。
示例：[1,2,5,3,4,null,6] -> 1->2->3->4->5->6
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：Morris 变体，O(1) 额外空间
# 时间 O(n)，空间 O(1)
# ---------------------------------------------------------------------------
def flatten(root: Optional[TreeNode]) -> None:
    cur = root
    while cur:
        if cur.left:
            pre = cur.left
            while pre.right:
                pre = pre.right
            pre.right = cur.right
            cur.right = cur.left
            cur.left = None
        cur = cur.right


# ---------------------------------------------------------------------------
# 方法二（次优）：反前序递归（右->左->根），O(h) 栈
# ---------------------------------------------------------------------------
def flatten_reverse(root: Optional[TreeNode]) -> None:
    prev = None

    def dfs(node):
        nonlocal prev
        if node is None:
            return
        dfs(node.right)
        dfs(node.left)
        node.right = prev
        node.left = None
        prev = node

    dfs(root)


# ---------------------------------------------------------------------------
# 方法三（暴力）：前序存列表再串接，O(n) 额外空间
# ---------------------------------------------------------------------------
def flatten_naive(root: Optional[TreeNode]) -> None:
    if root is None:
        return
    nodes: List[TreeNode] = []

    def preorder(node):
        if node is None:
            return
        nodes.append(node)
        preorder(node.left)
        preorder(node.right)

    preorder(root)
    for i in range(len(nodes) - 1):
        nodes[i].left = None
        nodes[i].right = nodes[i + 1]
    nodes[-1].left = None
    nodes[-1].right = None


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


def to_right_list(root):
    out = []
    while root:
        out.append(root.val)
        assert root.left is None, "left 指针应为空"
        root = root.right
    return out


if __name__ == "__main__":
    cases = [
        ([1, 2, 5, 3, 4, None, 6], [1, 2, 3, 4, 5, 6]),
        ([], []),
        ([1], [1]),
    ]
    for values, expected in cases:
        for fn in (flatten, flatten_reverse, flatten_naive):
            root = build_tree(values)
            fn(root)
            got = to_right_list(root)
            status = "OK" if got == expected else "FAIL"
            print(f"{status} {fn.__name__} {values} -> {got}")
