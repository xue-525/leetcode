"""
LeetCode 23 - 合并 K 个升序链表（Merge k Sorted Lists）

给你一个链表数组，每个链表都已按升序排列。请你将所有链表合并到一个升序链表
中，返回合并后的链表。

示例：lists = [[1,4,5],[1,3,4],[2,6]]  ->  1->1->2->3->4->4->5->6
"""

import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 解法一：最小堆（优先队列）
# 时间复杂度 O(N log k)，空间复杂度 O(k)，N 为总节点数，k 为链表数
# ---------------------------------------------------------------------------
def merge_k_lists_heap(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    # 堆里放 (节点值, 链表序号, 节点)，序号用于值相等时避免比较 ListNode
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)        # 取当前最小
        tail.next = node
        tail = tail.next
        if node.next:                           # 该链表后继入堆
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


# ---------------------------------------------------------------------------
# 解法二：分治两两合并
# 时间复杂度 O(N log k)，空间复杂度 O(1)（迭代合并，不计递归栈）
# ---------------------------------------------------------------------------
def merge_k_lists_divide(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    if not lists:
        return None

    def merge2(l1, l2):
        dummy = ListNode()
        tail = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                tail.next, l1 = l1, l1.next
            else:
                tail.next, l2 = l2, l2.next
            tail = tail.next
        tail.next = l1 if l1 else l2
        return dummy.next

    # 每轮把相邻两条合并，链表数减半，直到只剩一条
    while len(lists) > 1:
        merged = []
        for i in range(0, len(lists), 2):
            l1 = lists[i]
            l2 = lists[i + 1] if i + 1 < len(lists) else None
            merged.append(merge2(l1, l2))
        lists = merged
    return lists[0]


def build_list(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head):
    res = []
    while head:
        res.append(head.val)
        head = head.next
    return res


if __name__ == "__main__":
    cases = [
        ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
        ([], []),
        ([[]], []),
        ([[], [1]], [1]),
        ([[5], [4], [3], [2], [1]], [1, 2, 3, 4, 5]),
    ]
    for lists_vals, expected in cases:
        l1 = [build_list(v) for v in lists_vals]
        l2 = [build_list(v) for v in lists_vals]
        r1 = to_list(merge_k_lists_heap(l1))
        r2 = to_list(merge_k_lists_divide(l2))
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {lists_vals} -> 堆={r1} 分治={r2}")
