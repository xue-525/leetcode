# 链表（Linked List）完整指南

## 一、什么是链表

链表是一种**线性数据结构**，由一系列节点组成。每个节点包含两部分：

```
┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│  val  │   next ──────▶│  val  │   next ──────▶│  val  │  None   │
└──────────────────┘    └──────────────────┘    └──────────────────┘
     节点 1                   节点 2                   节点 3（尾）
```

- `val`：节点存储的数据
- `next`：指向下一个节点的**指针（引用）**

与数组不同，链表的节点在内存中**不连续存储**，靠指针串联。

---

## 二、链表的类型

### 1. 单链表（Singly Linked List）

每个节点只有一个 `next` 指针，只能从头到尾单向遍历。

```
head → 1 → 2 → 3 → 4 → None
```

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

### 2. 双链表（Doubly Linked List）

每个节点有 `prev` 和 `next` 两个指针，可双向遍历。

```
None ← 1 ⇄ 2 ⇄ 3 ⇄ 4 → None
```

```python
class DoublyListNode:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next
```

### 3. 循环链表（Circular Linked List）

尾节点的 `next` 指回头节点，形成环。

```
head → 1 → 2 → 3 → 4 ─┐
       └─────────────────┘
```

---

## 三、链表 vs 数组

| 对比项 | 数组 | 链表 |
|---|---|---|
| 内存分配 | 连续 | 不连续 |
| 随机访问 | O(1)，下标直接定位 | O(n)，必须从头遍历 |
| 头部插入/删除 | O(n)，需整体移位 | **O(1)** |
| 中间插入/删除 | O(n)，需整体移位 | O(1)（已知前驱节点） |
| 尾部追加 | O(1)（均摊） | O(n)（需遍历到尾） |
| 额外内存 | 无 | 每个节点多一个指针 |
| 缓存友好性 | 高（连续内存） | 低（指针跳转） |

**选链表的场景**：频繁在头部或中间插入/删除，数据量不固定。  
**选数组的场景**：需要随机访问，读多写少。

---

## 四、基本操作与代码

### 构建链表

```python
# 从列表构建链表，返回头节点
def build_linked_list(values):
    dummy = ListNode(0)
    cur = dummy
    for val in values:
        cur.next = ListNode(val)
        cur = cur.next
    return dummy.next

# 打印链表
def print_linked_list(head):
    vals = []
    while head:
        vals.append(str(head.val))
        head = head.next
    print(" → ".join(vals) + " → None")

head = build_linked_list([1, 2, 3, 4, 5])
print_linked_list(head)  # 1 → 2 → 3 → 4 → 5 → None
```

### 遍历

```python
cur = head
while cur:
    print(cur.val)
    cur = cur.next
```

### 插入节点

**头部插入（O(1)）：**
```python
new_node = ListNode(0)
new_node.next = head
head = new_node
```

**在节点 prev 之后插入（O(1)）：**
```python
new_node = ListNode(val)
new_node.next = prev.next
prev.next = new_node
```

**注意顺序**：必须先接上 `new_node.next`，再断开 `prev.next`，否则会丢失后续节点。

### 删除节点

**删除 prev 的下一个节点（O(1)）：**
```python
prev.next = prev.next.next
```

**删除头节点（O(1)）：**
```python
head = head.next
```

---

## 五、核心技巧

### 技巧 1：虚拟头节点（Dummy Node）

在链表头部前加一个哑节点 `dummy`，统一处理头节点与普通节点，避免单独处理边界情况。

```python
dummy = ListNode(0)
dummy.next = head
cur = dummy

# ... 操作链表 ...

return dummy.next  # 真正的头节点
```

**适用场景**：删除头节点、合并链表、在头部插入节点。

**没有 dummy 的困境：**
```python
# 删除值为 val 的所有节点，不用 dummy 需要单独处理头节点
if head and head.val == val:
    head = head.next
# 还需要处理连续多个头节点值相等的情况，逻辑复杂
```

**用 dummy 之后：**
```python
dummy = ListNode(0, head)
cur = dummy
while cur.next:
    if cur.next.val == val:
        cur.next = cur.next.next  # 统一处理，无需特判头节点
    else:
        cur = cur.next
return dummy.next
```

---

### 技巧 2：快慢指针（Floyd's Algorithm）

两个指针从同一起点出发，快指针每次走 2 步，慢指针每次走 1 步。

**用途 1：找链表中点**

```python
slow, fast = head, head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
# 循环结束时，slow 指向中点（偶数长度时为后中点）
```

```
链表：1 → 2 → 3 → 4 → 5
                   ↑
                  slow（中点）
```

**用途 2：判断链表是否有环（LeetCode 141）**

```python
slow, fast = head, head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
        return True  # 快慢指针相遇，有环
return False
```

**为什么有环一定会相遇？**  
快指针每轮比慢指针多走 1 步，进入环后两者距离每轮缩小 1，最终必然追上。

**用途 3：找倒数第 k 个节点（LeetCode 19）**

```python
fast = head
for _ in range(k):      # fast 先走 k 步
    fast = fast.next

slow = head
while fast:             # 同步前进，fast 到尾时 slow 到倒数第 k 个
    slow = slow.next
    fast = fast.next
```

---

### 技巧 3：双指针消除长度差

两个指针分别遍历两条链表，到达末尾后换到另一条链表的头部继续走，总路程相等时必然同时到达目标节点（LeetCode 160）。

```python
pA, pB = headA, headB
while pA is not pB:
    pA = pA.next if pA else headB
    pB = pB.next if pB else headA
return pA
```

---

### 技巧 4：反转链表（迭代）

```python
def reverseList(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next   # 暂存后继
        cur.next = prev  # 反转指针
        prev = cur       # prev 前进
        cur = nxt        # cur 前进
    return prev          # prev 是新头节点
```

**逐步示意：**
```
初始：None ← prev  cur → 1 → 2 → 3 → None

步骤 1：None ← 1   prev=1, cur=2
步骤 2：None ← 1 ← 2   prev=2, cur=3
步骤 3：None ← 1 ← 2 ← 3   prev=3, cur=None

返回 prev（新头节点 3）
```

---

### 技巧 5：反转链表（递归）

```python
def reverseList(head):
    if not head or not head.next:
        return head
    new_head = reverseList(head.next)  # 递归反转后半段
    head.next.next = head              # 让下一个节点指回当前节点
    head.next = None                   # 断开当前节点的 next
    return new_head
```

递归版本更简洁，但栈深度为 O(n)，链表过长时可能栈溢出。

---

## 六、常见题型与思路速查

| 题目 | 关键技巧 | 核心思路 |
|---|---|---|
| LeetCode 206 反转链表 | 迭代双指针 | prev/cur 逐步反转 |
| LeetCode 141 环形链表 | 快慢指针 | 有环则必相遇 |
| LeetCode 142 环形链表 II | 快慢指针 + 数学 | 相遇后一指针回头节点，同速再走找入口 |
| LeetCode 160 相交链表 | 双指针消长度差 | 两指针互换起点，总路程相等 |
| LeetCode 21 合并有序链表 | dummy 节点 | 比较大小逐步接入 |
| LeetCode 23 合并 K 个链表 | 堆 / 分治 | 最小堆维护当前最小节点 |
| LeetCode 19 删除倒数第 N 个 | 快慢指针 | fast 先走 N 步 |
| LeetCode 876 链表中点 | 快慢指针 | fast 走两步 slow 走一步 |
| LeetCode 234 回文链表 | 快慢 + 反转 | 找中点，反转后半段，逐一比较 |
| LeetCode 25 K 个一组翻转 | 反转子段 | 每 K 个节点反转一次 |
| LeetCode 148 链表排序 | 归并排序 | 找中点拆分，递归排序，合并 |

---

## 七、环形链表 II 的数学推导

这是双指针最精妙的应用，值得单独讲解。

**设定：**
- 头节点到环入口的距离为 `a`
- 环的长度为 `b`
- 快慢指针在环内某点相遇

**相遇时的路程：**
```
慢指针走了：a + x          （x 是入环后走的距离）
快指针走了：a + x + n·b    （多走了 n 圈）
快指针是慢指针的 2 倍：
  2(a + x) = a + x + n·b
  a + x = n·b
  a = n·b - x
```

**结论**：相遇后，将一个指针移回 `head`，两指针同速前进，再走 `a` 步后在**环入口相遇**。

```python
def detectCycle(head):
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:             # 找到相遇点
            slow = head              # 一指针回头
            while slow is not fast:  # 同速前进
                slow = slow.next
                fast = fast.next
            return slow              # 环入口
    return None
```

---

## 八、Python 实现注意事项

### 1. 修改指针前先保存后继

```python
# 错误：丢失 cur.next
cur.next = prev
cur = cur.next  # cur.next 已被修改，实际变成了 prev

# 正确：先保存
nxt = cur.next
cur.next = prev
cur = nxt
```

### 2. 用 `is` 而非 `==` 比较节点

```python
while slow is not fast:  # 正确：判断是否为同一节点对象
while slow != fast:      # 错误：可能比较节点值，且 ListNode 未实现 __eq__
```

### 3. 双重判断避免空指针

```python
while fast and fast.next:  # 先判断 fast 不为 None，再判断 fast.next
    fast = fast.next.next  # 若只写 while fast.next，fast 为 None 时报错
```

---

## 九、复杂度速查

| 操作 | 时间 | 说明 |
|---|---|---|
| 遍历 | O(n) | 从头走到尾 |
| 头部插入/删除 | O(1) | 只改头指针 |
| 已知前驱的插入/删除 | O(1) | 只改指针 |
| 按值查找 | O(n) | 必须遍历 |
| 按下标访问 | O(n) | 必须从头数 |
| 反转 | O(n) | 遍历一次 |
| 找中点 | O(n) | 快慢指针遍历一次 |
