"""
LeetCode 19 - 删除链表的倒数第 N 个结点（Remove Nth Node From End of List）

给你一个链表，删除链表的倒数第 n 个结点，并且返回链表的头结点。
要求：尽量一趟扫描完成。

示例：head = 1->2->3->4->5, n = 2  ->  1->2->3->5
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 最优解：虚拟头 + 快慢指针（间隔 n），一趟扫描
# 时间复杂度 O(L)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)       # 虚拟头，统一处理"删除真实头节点"的情形
    fast = slow = dummy

    # fast 先走 n+1 步，使 fast 与 slow 之间始终保持 n 个节点的间隔
    for _ in range(n + 1):
        fast = fast.next

    # 两指针同速前进，fast 到末尾时，slow 恰好停在待删节点的前驱
    while fast:
        fast = fast.next
        slow = slow.next

    slow.next = slow.next.next      # 跳过（删除）倒数第 n 个节点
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
        ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
        ([1], 1, []),                   # 删唯一节点
        ([1, 2], 1, [1]),               # 删尾
        ([1, 2], 2, [2]),               # 删头
        ([1, 2, 3], 3, [2, 3]),         # 删头（n == 长度）
    ]
    for values, n, expected in cases:
        got = to_list(remove_nth_from_end(build_list(values), n))
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {values} n={n} -> {got}")
