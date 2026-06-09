# LeetCode 234 - 回文链表（Palindrome Linked List）

## 题目描述

给你一个单链表的头节点 `head`，请你判断该链表是否为**回文链表**。如果是，返回 `True`；否则返回 `False`。

> 回文：正着读和倒着读完全相同。

**示例：**
```
输入：head = 1 → 2 → 2 → 1        输出：True
输入：head = 1 → 2 → 3 → 2 → 1    输出：True
输入：head = 1 → 2                输出：False
```

**进阶：** 你能否用 **O(n) 时间复杂度和 O(1) 空间复杂度**解决此题？

---

## 链表节点定义

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

---

## 方法一：转数组 + 双指针（最直观）

### 核心思想

链表不能像数组那样随机访问、也不能从尾部往前走。最简单的办法就是先把所有值
**复制到数组**里，再用头尾双指针向中间夹逼比较。

### 代码

```python
def is_palindrome_array(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    left, right = 0, len(vals) - 1
    while left < right:
        if vals[left] != vals[right]:
            return False
        left += 1
        right -= 1
    return True
```

### 复杂度

| 项目 | 复杂度 |
|------|--------|
| 时间 | O(n) |
| 空间 | O(n)，额外开了一个数组 |

> 思路简单、几乎不会出错，面试中可以先说这个方案兜底，再讲进阶解法。

---

## 方法二：快慢指针找中点 + 反转后半段（推荐）

这是满足进阶要求 **O(1) 额外空间**的标准解法，把两个经典链表技巧组合在一起：
**快慢指针找中点** + **反转链表**（即 LeetCode 206）。

### 整体步骤

1. **快慢指针找中点**：`fast` 每次走两步，`slow` 每次走一步。`fast` 到尾部时，
   `slow` 正好在中间。
2. **反转后半段**：从中点之后开始把链表掉头。
3. **双指针比较**：前半段从头开始、后半段从（反转后的）头开始，逐一比对。
4. **（可选）恢复链表**：把后半段再反转回去，避免修改了调用方的数据结构。

### 单步演示

以 `1 → 2 → 3 → 2 → 1` 为例：

```
找中点:   slow 停在中间的 3
          1 → 2 → 3 → 2 → 1
                  ↑slow

反转后半: 后半段 2 → 1 反转为 1 → 2
          前半: 1 → 2 → 3
          后半: 1 → 2

逐一比较: 1==1, 2==2  → 全部相等 → True
```

### 关键点：快慢指针的循环条件

```python
while fast.next and fast.next.next:
    slow = slow.next
    fast = fast.next.next
```

这种写法让 `slow` 停在**中点（或左中点）**，使得 `slow.next` 恰好是“后半段”的开头：

- **奇数长度** `1 2 3 2 1`：`slow` 停在正中间的 `3`，后半段 = `2 1`，
  正中间元素不参与比较，不影响回文判断。
- **偶数长度** `1 2 2 1`：`slow` 停在左半的第二个 `2`（下标 1），
  前半段 = `1 2`，后半段 = `2 1`，两段长度相等。

### 代码

```python
def is_palindrome_optimal(head):
    if head is None or head.next is None:
        return True

    # 1. 快慢指针找中点
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # 2. 反转后半段
    second_half = reverse(slow.next)

    # 3. 前后两段逐一比较
    p1, p2 = head, second_half
    result = True
    while result and p2:          # 后半段较短，以它为终止条件
        if p1.val != p2.val:
            result = False
        p1 = p1.next
        p2 = p2.next

    # 4. 恢复链表结构（可选，但是好习惯）
    slow.next = reverse(second_half)
    return result


def reverse(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```

### 复杂度

| 项目 | 复杂度 |
|------|--------|
| 时间 | O(n)，找中点 + 反转 + 比较都是线性 |
| 空间 | O(1)，只用了常数个指针 |

---

## 知识点讲解

### 1. 快慢指针（Floyd 龟兔指针）

快慢指针是链表的核心套路之一，用一个走得快、一个走得慢的指针获取链表的结构信息：

- **找中点**：快指针速度是慢指针的两倍，快指针到尾，慢指针到中（本题用法）。
- **判环**：若链表有环，快指针一定会追上慢指针（LeetCode 141 / 142）。
- **找倒数第 k 个**：让快指针先走 k 步，再一起走（LeetCode 19）。

**中点落点取决于循环条件**，需要根据题目仔细选择：

| 循环条件 | 偶数长度时 slow 落点 |
|----------|----------------------|
| `while fast.next and fast.next.next` | 左中点（本题用） |
| `while fast and fast.next` | 右中点 |

本题用左中点写法，能让 `slow.next` 干净地切出后半段。

### 2. 为什么要反转后半段？

单链表只能从前往后遍历，**没法从尾部往回比较**。把后半段反转之后，就得到了一条
“从中间往尾部方向”可正向遍历的链表，于是前半段（正向）与后半段（反转后正向）
就能同步比较，省去了数组的 O(n) 空间。

### 3. 比较时为什么以后半段为终止条件？

奇数长度时，前半段会比后半段多出中间那一个节点。以较短的后半段 `p2` 作为
`while` 终止条件，能自动跳过中间节点，无需特殊判断奇偶。

### 4. 记得恢复链表（工程好习惯）

方法二会**就地修改**原链表的指针。在算法题里通常无所谓，但在真实工程中，
一个“判断”函数不应有破坏数据结构的副作用。比较完后再 `reverse` 一次把后半段
还原，是更严谨的做法（本仓库代码里已通过“恢复后=...”验证了这一点）。

### 5. 三种思路对比

| 维度 | 数组 + 双指针 | 快慢指针 + 反转 |
|------|---------------|-----------------|
| 时间 | O(n) | O(n) |
| 空间 | O(n) | O(1) ✅ 满足进阶 |
| 实现难度 | 简单 | 中等 |
| 副作用 | 无 | 会改链表（需恢复） |
| 推荐场景 | 快速兜底 / 时间紧 | 面试加分 / 空间受限 |

### 6. 关联题目

- **LeetCode 206** 反转链表（本题方法二的子过程，见 `leetcode_206_reverse_linked_list.md`）
- **LeetCode 876** 链表的中间结点（快慢指针找中点）
- **LeetCode 141 / 142** 环形链表（快慢指针判环）
- **LeetCode 143** 重排链表（找中点 + 反转 + 合并，组合套路同源）
- **LeetCode 160** 相交链表（链表双指针专题，见 `leetcode_160_intersection_linked_list.md`）

> 本题是“找中点 + 反转链表”两大基本功的综合应用，吃透后，143 重排链表等组合题
> 都能水到渠成。
