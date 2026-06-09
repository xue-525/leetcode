"""
LeetCode 21 - 合并两个有序链表（Merge Two Sorted Lists）

将两个升序链表合并为一个新的升序链表并返回。新链表是通过拼接给定的两个链表
的所有节点组成的。

示例：l1 = 1->2->4, l2 = 1->3->4  ->  1->1->2->3->4->4
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：虚拟头节点 + 双指针归并
# 时间复杂度 O(m + n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode()          # 虚拟头，免去单独处理首节点
    tail = dummy                # tail 始终指向已合并部分的末尾

    while l1 and l2:
        if l1.val <= l2.val:    # 取较小者接到结果尾部
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next

    # 必有一条已走完，把另一条剩余部分整体接上即可
    tail.next = l1 if l1 else l2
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
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
        ([1, 2, 3], [], [1, 2, 3]),
        ([5], [1, 2, 3], [1, 2, 3, 5]),
    ]
    for a, b, expected in cases:
        got = to_list(merge_two_lists(build_list(a), build_list(b)))
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {a} + {b} -> {got}")
