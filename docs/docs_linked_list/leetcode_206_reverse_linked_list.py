"""
LeetCode 206 - 反转链表（Reverse Linked List）

给你单链表的头节点 head，请你反转链表，并返回反转后的链表。
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


# ---------------------------------------------------------------------------
# 方法一：迭代法（推荐）
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def reverse_list_iterative(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    curr = head
    while curr:
        nxt = curr.next      # 暂存下一个节点，防止断链丢失
        curr.next = prev     # 反转当前节点的指针
        prev = curr          # prev 前移
        curr = nxt           # curr 前移
    return prev              # prev 最终指向原链表尾部，即新头节点


# ---------------------------------------------------------------------------
# 方法二：递归法
# 时间复杂度 O(n)，空间复杂度 O(n)（递归调用栈）
# ---------------------------------------------------------------------------
def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    # 递归终止条件：空链表或只剩一个节点
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursive(head.next)  # 先反转后面的部分
    head.next.next = head                         # 让后一个节点指回自己
    head.next = None                              # 断开自己原来的指针
    return new_head


# ---------------------------------------------------------------------------
# 辅助函数：列表 <-> 链表，方便测试
# ---------------------------------------------------------------------------
def build_list(values) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_python_list(head: Optional[ListNode]):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


if __name__ == "__main__":
    head = build_list([1, 2, 3, 4, 5])
    print("迭代法:", to_python_list(reverse_list_iterative(head)))  # [5, 4, 3, 2, 1]

    head = build_list([1, 2, 3, 4, 5])
    print("递归法:", to_python_list(reverse_list_recursive(head)))  # [5, 4, 3, 2, 1]

    print("空链表:", to_python_list(reverse_list_iterative(None)))  # []
