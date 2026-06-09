"""
LeetCode 2 - 两数相加（Add Two Numbers）

给你两个非空链表，表示两个非负整数。它们每位数字都是按照逆序的方式存储的，
每个节点只能存储一位数字。请你将两个数相加，并以相同形式返回一个表示和的链表。

示例：l1 = 2->4->3 (表示 342), l2 = 5->6->4 (表示 465)
      和为 807  ->  7->0->8
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：模拟竖式加法 + 进位 carry + 虚拟头节点
# 时间复杂度 O(max(m, n))，空间复杂度 O(1)（不计结果链表）
# ---------------------------------------------------------------------------
def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    carry = 0                       # 进位

    # 逆序存储 -> 表头就是个位，直接从头往后逐位相加
    while l1 or l2 or carry:
        x = l1.val if l1 else 0
        y = l2.val if l2 else 0
        total = x + y + carry
        carry, digit = divmod(total, 10)   # 商是进位，余数是本位
        tail.next = ListNode(digit)
        tail = tail.next
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next

    return dummy.next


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
        ([2, 4, 3], [5, 6, 4], [7, 0, 8]),       # 342 + 465 = 807
        ([0], [0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]),  # 进位扩位
        ([5], [5], [0, 1]),                       # 5 + 5 = 10
        ([1], [9, 9], [0, 0, 1]),                 # 不等长 + 进位
    ]
    for a, b, expected in cases:
        got = to_list(add_two_numbers(build_list(a), build_list(b)))
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {a} + {b} -> {got}")
