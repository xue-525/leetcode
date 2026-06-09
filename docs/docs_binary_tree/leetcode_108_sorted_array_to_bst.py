"""
LeetCode 108 - 将有序数组转换为二叉搜索树（Convert Sorted Array to BST）

升序数组 -> 高度平衡 BST。取中点当根，左右半段递归。
示例：nums = [-10,-3,0,5,9] -> 合法平衡 BST
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：下标分治，无数组复制
# 时间 O(n)，空间 O(log n)
# ---------------------------------------------------------------------------
def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    def build(lo: int, hi: int) -> Optional[TreeNode]:
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        node = TreeNode(nums[mid])
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(nums) - 1)


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：切片递归，可读性高但有复制开销
# 时间 O(n log n)，空间 O(n log n)
# ---------------------------------------------------------------------------
def sorted_array_to_bst_slice(nums: List[int]) -> Optional[TreeNode]:
    if not nums:
        return None
    mid = len(nums) // 2
    root = TreeNode(nums[mid])
    root.left = sorted_array_to_bst_slice(nums[:mid])
    root.right = sorted_array_to_bst_slice(nums[mid + 1:])
    return root


def inorder_vals(node):
    """中序遍历收集值，用于验证是否为升序（BST 性质）。"""
    if node is None:
        return []
    return inorder_vals(node.left) + [node.val] + inorder_vals(node.right)


def height_balanced(node):
    """返回 (是否平衡, 高度)。"""
    if node is None:
        return True, 0
    lb, lh = height_balanced(node.left)
    rb, rh = height_balanced(node.right)
    return lb and rb and abs(lh - rh) <= 1, 1 + max(lh, rh)


if __name__ == "__main__":
    cases = [[-10, -3, 0, 5, 9], [1, 2, 3, 4, 5, 6, 7], [1], []]
    for nums in cases:
        root = sorted_array_to_bst(nums)
        ok_sorted = inorder_vals(root) == nums
        ok_balanced = height_balanced(root)[0]
        status = "OK" if ok_sorted and ok_balanced else "FAIL"
        print(f"{status} {nums} -> 中序={inorder_vals(root)} 平衡={ok_balanced}")
