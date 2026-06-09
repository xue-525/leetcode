# LeetCode 206 - 反转链表（Reverse Linked List）

## 题目描述

给你单链表的头节点 `head`，请你反转链表，并返回反转后的链表。

**示例：**
```
输入：head = 1 → 2 → 3 → 4 → 5 → null
输出：       5 → 4 → 3 → 2 → 1 → null
```

**进阶：** 链表可以用迭代或递归两种方式完成反转，你能否用两种方法解决这道题？

---

## 链表节点定义

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

---

## 方法一：迭代法（推荐）

### 核心思想

遍历链表，**逐个把每个节点的 `next` 指针掉头**，让它指向前一个节点。

需要三个指针配合：
- `prev`：已经反转好的部分的头（初始为 `None`）
- `curr`：当前正在处理的节点
- `nxt`：临时保存 `curr.next`，**防止改向后找不到后续节点**

### 单步演示

以 `1 → 2 → 3` 为例，关注每一轮循环结束后的状态：

```
初始:    prev=None    curr=1 → 2 → 3

第1轮:   None ← 1     curr=2 → 3        (prev=1)
第2轮:   None ← 1 ← 2  curr=3           (prev=2)
第3轮:   None ← 1 ← 2 ← 3  curr=None    (prev=3)

curr 为 None，循环结束，返回 prev = 3（新头节点）
```

每一轮的四步顺序**不能颠倒**：先存后继 → 改指针 → 两个指针各前移一位。

### 代码

```python
def reverse_list_iterative(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next      # 1. 暂存下一个节点，防止断链
        curr.next = prev     # 2. 反转当前节点指针
        prev = curr          # 3. prev 前移
        curr = nxt           # 4. curr 前移
    return prev              # prev 指向原尾节点，即新头
```

### 复杂度

| 项目 | 复杂度 |
|------|--------|
| 时间 | O(n)，每个节点访问一次 |
| 空间 | O(1)，只用了常数个指针 |

---

## 方法二：递归法

### 核心思想

假设链表 `head → (后续部分)`，**先递归反转“后续部分”**，再处理 `head` 自己。

递归调用 `reverse(head.next)` 会返回反转后子链表的新头 `new_head`，
此时 `head.next` 仍然指向子链表反转前的头（也就是反转后的尾）。
我们只需让这个尾节点指回 `head`，再断开 `head` 原来的指针即可。

```
反转 head=1, 链表 1 → 2 → 3 → 4 → 5

先递归得到:  1 → 2 → 3 → 4 ← 5   (new_head=5, 但 1→2 还没动)
                          ↑
                  head.next == 4

执行 head.next.next = head:   让 2 指回 1
执行 head.next = None:         断开 1→2
```

### 代码

```python
def reverse_list_recursive(head):
    if head is None or head.next is None:   # 递归终止：空或单节点
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head     # 后一个节点指回自己
    head.next = None          # 断开原指针，避免成环
    return new_head           # 新头始终透传到最外层
```

### 复杂度

| 项目 | 复杂度 |
|------|--------|
| 时间 | O(n) |
| 空间 | O(n)，递归调用栈深度等于链表长度 |

---

## 知识点讲解

### 1. 为什么必须先暂存 `next`？

链表只能单向访问，节点之间靠 `next` 指针连接。一旦执行 `curr.next = prev`，
原本的 `curr.next` 就被覆盖了，**后面的节点会彻底丢失**。所以必须先用临时变量
`nxt` 把它存下来，这是链表原地操作的通用套路。

### 2. 两个易错点

- **断链丢失**：忘记暂存 `next`，改完指针就找不到后续节点。
- **成环**：递归法中如果不写 `head.next = None`，最后两个节点会互相指向，
  形成 `1 ⇄ 2` 的环，遍历时死循环。

### 3. 迭代 vs 递归对比

| 维度 | 迭代法 | 递归法 |
|------|--------|--------|
| 空间复杂度 | O(1) | O(n) 栈空间 |
| 可读性 | 直观，易调试 | 思路优雅，但抽象 |
| 风险 | 无 | 链表过长可能栈溢出 |
| 推荐场景 | 面试/生产首选 | 理解递归、训练思维 |

### 4. “虚拟头节点”小技巧

构建链表时常用 **dummy（哨兵）头节点** 简化代码，避免单独处理头指针：

```python
dummy = ListNode()
tail = dummy
for v in values:
    tail.next = ListNode(v)
    tail = tail.next
head = dummy.next   # 真正的头节点
```

### 5. 关联题目

- **LeetCode 92** 反转链表 II（反转指定区间 `[left, right]`）
- **LeetCode 25** K 个一组翻转链表
- **LeetCode 234** 回文链表（常用反转后半段判断）
- **LeetCode 160** 相交链表（同属链表双指针/指针操作专题）

掌握本题的“三指针掉头”模板后，上述进阶题都可以在此基础上扩展。
