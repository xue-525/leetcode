"""
LeetCode 437 - 路径总和 III（Path Sum III）

统计自上而下连续路径中和为 targetSum 的条数（起止任意）。
本质 = 树上版"和为 K 的子数组"（前缀和 + 哈希表）。
示例：root=[10,5,-3,3,2,null,11,3,-2,null,1], target=8 -> 3
"""

from collections import defaultdict, deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode" = None, right: "TreeNode" = None):
        self.val = val
        self.left = left
        self.right = right


# ---------------------------------------------------------------------------
# 方法一（最优）：前缀和 + 哈希表，DFS 下行记录、回溯撤销
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def path_sum(root: Optional[TreeNode], target: int) -> int:
    cnt = defaultdict(int)
    cnt[0] = 1
    ans = 0

    def dfs(node, prefix):
        nonlocal ans
        if node is None:
            return
        prefix += node.val
        ans += cnt[prefix - target]
        cnt[prefix] += 1
        dfs(node.left, prefix)
        dfs(node.right, prefix)
        cnt[prefix] -= 1

    dfs(root, 0)
    return ans


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：双重递归，枚举每个起点
# 时间 O(n^2)，空间 O(h)
# ---------------------------------------------------------------------------
def path_sum_naive(root: Optional[TreeNode], target: int) -> int:
    if root is None:
        return 0

    def count_from(node, remain) -> int:
        if node is None:
            return 0
        cnt = 0
        remain -= node.val
        if remain == 0:
            cnt += 1
        cnt += count_from(node.left, remain)
        cnt += count_from(node.right, remain)
        return cnt

    return (count_from(root, target)
            + path_sum_naive(root.left, target)
            + path_sum_naive(root.right, target))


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
        ([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1], 8, 3),
        ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1], 22, 3),
        ([], 0, 0),
    ]
    for values, target, expected in cases:
        r1 = path_sum(build_tree(values), target)
        r2 = path_sum_naive(build_tree(values), target)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} target={target} -> 最优={r1} 暴力={r2}")
