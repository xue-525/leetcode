"""
LeetCode 105 - 从前序与中序遍历序列构造二叉树

前序首元素是根，用它在中序里切分左右子树，递归重建。
示例：preorder=[3,9,20,15,7], inorder=[9,3,15,20,7] -> [3,9,20,null,null,15,7]
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：哈希表 O(1) 定位 + 下标分治
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    idx_in = {val: i for i, val in enumerate(inorder)}

    def build(pre_lo, pre_hi, in_lo, in_hi):
        if pre_lo > pre_hi:
            return None
        root_val = preorder[pre_lo]
        root = TreeNode(root_val)
        idx = idx_in[root_val]
        left_size = idx - in_lo
        root.left = build(pre_lo + 1, pre_lo + left_size, in_lo, idx - 1)
        root.right = build(pre_lo + left_size + 1, pre_hi, idx + 1, in_hi)
        return root

    return build(0, len(preorder) - 1, 0, len(inorder) - 1)


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：切片 + 线性查找
# 时间 O(n^2)，空间 O(n^2)
# ---------------------------------------------------------------------------
def build_tree_naive(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    if not preorder:
        return None
    root_val = preorder[0]
    root = TreeNode(root_val)
    idx = inorder.index(root_val)
    root.left = build_tree_naive(preorder[1:idx + 1], inorder[:idx])
    root.right = build_tree_naive(preorder[idx + 1:], inorder[idx + 1:])
    return root


def preorder_vals(node):
    if node is None:
        return []
    return [node.val] + preorder_vals(node.left) + preorder_vals(node.right)


def inorder_vals(node):
    if node is None:
        return []
    return inorder_vals(node.left) + [node.val] + inorder_vals(node.right)


if __name__ == "__main__":
    cases = [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([1, 2], [2, 1]),
        ([], []),
    ]
    for pre, ino in cases:
        for fn in (build_tree, build_tree_naive):
            root = fn(pre, ino)
            ok = preorder_vals(root) == pre and inorder_vals(root) == ino
            print(f"{'OK' if ok else 'FAIL'} {fn.__name__} pre={pre} in={ino}")
