"""
LeetCode 148 - 排序链表（Sort List）

给你链表的头结点 head，请将其按升序排列并返回排序后的链表。
进阶：O(n log n) 时间复杂度，O(1) 额外空间（自底向上归并）。

示例：head = 4->2->1->3  ->  1->2->3->4
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：自顶向下归并排序（快慢指针找中点 + 合并两有序链）
# 时间复杂度 O(n log n)，空间复杂度 O(log n)（递归栈）
# ---------------------------------------------------------------------------
def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    # 递归终止：空链表或单节点已有序
    if head is None or head.next is None:
        return head

    # 1. 快慢指针找中点，并断成两半
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    mid = slow.next
    slow.next = None                # 断开，前半段以 head 起，后半段以 mid 起

    # 2. 分别递归排序左右两半
    left = sort_list(head)
    right = sort_list(mid)

    # 3. 合并两个有序链表（复用 LeetCode 21 的思路）
    return merge(left, right)


def merge(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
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
        ([4, 2, 1, 3], [1, 2, 3, 4]),
        ([-1, 5, 3, 4, 0], [-1, 0, 3, 4, 5]),
        ([], []),
        ([1], [1]),
        ([2, 1], [1, 2]),
        ([3, 3, 1, 1, 2], [1, 1, 2, 3, 3]),  # 含重复，验证稳定
    ]
    for values, expected in cases:
        got = to_list(sort_list(build_list(values)))
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {values} -> {got}")
