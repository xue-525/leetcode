# LeetCode 160 - 相交链表（Intersection of Two Linked Lists）

## 题目描述

给你两个单链表的头节点 `headA` 和 `headB`，请你找出并返回两个单链表相交的起始节点。如果两个链表不存在相交节点，返回 `null`。

**示例 1：**
```
链表 A：      a1 → a2
                        ↘
                          c1 → c2 → c3
                        ↗
链表 B：b1 → b2 → b3

输出：c1（交点）
```

**示例 2：**
```
链表 A：a1 → a2 → a3
链表 B：b1 → b2

（两链表不相交）
输出：null
```

**注意：**
- 相交指的是**节点本身相同**（内存地址相同），不是节点值相同
- 两链表在交点之后完全共享同一段节点

---

## 方法一：双指针法（推荐）

### 核心思想

设链表 A 长度为 `a`，链表 B 长度为 `b`，公共尾部长度为 `c`。

用两个指针 `pA`、`pB` 分别从 `headA`、`headB` 出发同步前进：
- `pA` 走完 A 后，**跳到 `headB` 继续走**
- `pB` 走完 B 后，**跳到 `headA` 继续走**

两个指针各自走过的路程：

```
pA：(a - c) + c + (b - c) + c  =  a + b
pB：(b - c) + c + (a - c) + c  =  a + b
```

两者总路程相等，因此会在**交点同时到达**。若不相交，两者同时走到 `None`，循环结束。

### 图示（有交点）

```
A:   a1 → a2 → c1 → c2
B:   b1 → b2 → b3 → c1 → c2

pA 路径：a1 → a2 → c1 → c2 → None → b1 → b2 → b3 → [c1] ← 相遇
pB 路径：b1 → b2 → b3 → c1 → c2 → None → a1 → a2 → [c1] ← 相遇
```

### 代码

```python
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        pA, pB = headA, headB

        while pA is not pB:
            pA = pA.next if pA else headB
            pB = pB.next if pB else headA

        return pA  # 相交时返回交点，不相交时返回 None
```

**复杂度：**

| | 复杂度 |
|---|---|
| 时间 | O(m + n) |
| 空间 | O(1) |

---

## 方法二：哈希集合法

### 思想

先把链表 A 所有节点存入集合，再遍历链表 B，第一个出现在集合中的节点就是交点。

```python
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        visited = set()

        cur = headA
        while cur:
            visited.add(cur)
            cur = cur.next

        cur = headB
        while cur:
            if cur in visited:
                return cur
            cur = cur.next

        return None
```

**复杂度：**

| | 复杂度 |
|---|---|
| 时间 | O(m + n) |
| 空间 | O(m)，存储链表 A 的所有节点 |

---

## 方法三：长度差法

### 思想

先分别求出两链表长度，让较长的链表指针**提前走差值步**，然后两指针同步前进，相遇即为交点。

```python
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        def get_length(head):
            length = 0
            while head:
                length += 1
                head = head.next
            return length

        lenA, lenB = get_length(headA), get_length(headB)
        pA, pB = headA, headB

        # 让较长的链表先走差值步
        while lenA > lenB:
            pA = pA.next
            lenA -= 1
        while lenB > lenA:
            pB = pB.next
            lenB -= 1

        # 同步前进，找交点
        while pA is not pB:
            pA = pA.next
            pB = pB.next

        return pA
```

**复杂度：**

| | 复杂度 |
|---|---|
| 时间 | O(m + n) |
| 空间 | O(1) |

---

## 三种方法对比

| 对比项 | 双指针法 | 哈希集合法 | 长度差法 |
|---|---|---|---|
| 时间复杂度 | O(m + n) | O(m + n) | O(m + n) |
| 空间复杂度 | **O(1)** | O(m) | **O(1)** |
| 代码简洁度 | 极简（6 行核心） | 清晰易懂 | 较繁琐 |
| 需要额外遍历 | 否 | 否 | 需先求长度 |
| 面试推荐 | **首选** | 思路直观备用 | 理解原理用 |

---

## 执行过程逐步示意

**构造示例：**
```
A:   1 → 3 → 5
                 ↘
                   8 → 10
                 ↗
B:   2 → 4
```
a=3（非公共）+ 公共2，b=2（非公共）+ 公共2，c=2

```
初始：pA=1, pB=2

步骤 1：pA=3,   pB=4
步骤 2：pA=5,   pB=8
步骤 3：pA=8,   pB=10
步骤 4：pA=10,  pB=None → pB 跳到 headA=1
步骤 5：pA=None → pA 跳到 headB=2,  pB=3
步骤 6：pA=4,   pB=5
步骤 7：pA=8,   pB=8   → pA is pB，返回节点 8
```

---

## 知识点总结

### 1. 双指针消除长度差

两指针各走 `a + b` 步，天然对齐到同一位置，无需显式计算长度差。  
这是**利用总路程相等**来同步两个不等长序列的通用技巧，同类题目还有：

- LeetCode 142：环形链表 II（找环的入口）
- LeetCode 876：链表的中间节点（快慢指针）

### 2. 节点比较用 `is`，不用 `==`

```python
# 正确：比较的是内存地址（节点是否为同一个对象）
while pA is not pB:

# 错误：比较的是节点值，值相同不代表是同一节点
while pA.val != pB.val:
```

链表节点值可能重复，相交的判断依据是**同一个节点对象**，必须用 `is`。

### 3. 单链表的遍历模式

链表遍历的标准写法：

```python
cur = head
while cur:
    # 处理 cur 节点
    cur = cur.next
```

遍历结束后 `cur is None`，即走到了链表尾部之后。

### 4. `is` 与 `==` 的区别

| | `is` | `==` |
|---|---|---|
| 比较内容 | 内存地址（对象身份） | 值（通过 `__eq__` 方法） |
| 用于链表节点 | **正确** | 错误（值相同 ≠ 同一节点） |
| 用于 None 判断 | 推荐（`if x is None`） | 可用但不规范 |
| Python 小整数缓存 | `-5~256` 同一对象 | 无论如何比较值 |

### 5. 相关题目

| 题目 | 关联点 |
|---|---|
| LeetCode 141 | 环形链表（判断是否有环，快慢指针） |
| LeetCode 142 | 环形链表 II（找环入口，双指针数学推导） |
| LeetCode 876 | 链表的中间节点（快慢指针） |
| LeetCode 21 | 合并两个有序链表（链表基础操作） |
| LeetCode 206 | 反转链表（链表基础操作） |
