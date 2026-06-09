# LeetCode 138 - 随机链表的复制（Copy List with Random Pointer）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 138 |
| 难度 | 🟡 Medium |
| 标签 | 链表、哈希表、深拷贝 |

链表每个节点除 `next` 外还有一个 `random` 指针（指向链表中任意节点或 `None`）。构造该链表的**深拷贝**：`n` 个全新节点，`next` 与 `random` 都指向新链表中的节点。

> **核心本质**：难点是 `random` 可能**指向尚未被复制的节点**（前向引用），导致"边复制边连 random"时找不到对应的新节点。两种破解思路：①**哈希表**建立"原节点 → 新节点"的映射，分两趟先克隆再连指针；②**节点交织**——把每个拷贝节点插在原节点后面，借助 `原.next` 就是 `原的拷贝` 这一关系，O(1) 空间设置 random。一句话——**先解决"原节点↔新节点"的对应关系，再连 random**。

**示例：**
```
输入：head = [[7,null],[13,0],[11,4],[10,2],[1,0]]  （[值, random指向的下标]）
输出：结构完全相同的深拷贝
```

---

## 二、核心知识点突破

### 1. 难点：random 是"前向引用"

复制 `next` 很简单（顺序遍历即可），但 `random` 可能指向链表**后面还没创建**的节点。直接复制时，你拿到原节点的 `random`，却不知道它对应的**新节点**在哪——这就是本题的核心障碍。

### 2. 方法一：哈希表（直观，O(n) 空间）

用字典 `mapping[原节点] = 新节点`，分两趟：

1. **第一趟**：遍历原链表，为每个原节点 `new Node(val)`，建立映射（此时不连任何指针）。
2. **第二趟**：再遍历，借助映射把新节点的指针连好：
   `mapping[cur].next = mapping[cur.next]`、`mapping[cur].random = mapping[cur.random]`。

因为第一趟已把**所有**新节点建好，第二趟连 random 时一定能查到对应新节点，前向引用问题迎刃而解。

### 3. 方法二：节点交织（O(1) 空间，进阶最优）

不用哈希表，靠**结构本身**记录对应关系。三步：

**Step 1 交织**：在每个原节点后插入它的拷贝，形成 `A → A' → B → B' → C → C'`。此时 `原节点.next` 恰好是它的拷贝。

```
原: A → B → C
交织后: A → A' → B → B' → C → C'
```

**Step 2 连 random**：对每个原节点 `cur`，它的拷贝是 `cur.next`，而拷贝的 random 应指向 `cur.random` 的拷贝，即 `cur.random.next`：

```python
if cur.random:
    cur.next.random = cur.random.next   # 拷贝.random = 原random的拷贝
```

这一步精妙地利用了"任何原节点的拷贝都紧跟其后"。

**Step 3 拆分**：把交织链表拆回两条——恢复原链表的 `next`，同时抽出拷贝链表的 `next`。

### 4. 拆分时务必恢复原链表

面试中常要求**不破坏输入**。Step 3 拆分时既要串好拷贝链，也要把原链表的 `next` 还原回 `A → B → C`，否则留下副作用。

---

## 三、最优解法思路（Python3）

### 节点交织法（O(1) 空间）

```python
def copy_random_list(head: Optional[Node]) -> Optional[Node]:
    if head is None:
        return None

    # 1. 交织：A -> A' -> B -> B' -> ...
    curr = head
    while curr:
        copy = Node(curr.val, curr.next)
        curr.next = copy
        curr = copy.next

    # 2. 连 random：A'.random = A.random.next
    curr = head
    while curr:
        if curr.random:
            curr.next.random = curr.random.next
        curr = curr.next.next

    # 3. 拆分：恢复原链表，抽出拷贝链表
    curr = head
    copy_head = head.next
    while curr:
        copy = curr.next
        curr.next = copy.next                       # 恢复原链表
        copy.next = copy.next.next if copy.next else None  # 串拷贝链
        curr = curr.next

    return copy_head
```

### 哈希表法（更直观，O(n) 空间）

```python
def copy_random_list_hash(head):
    if head is None:
        return None
    mapping = {}
    curr = head
    while curr:                         # 第一趟：克隆所有节点
        mapping[curr] = Node(curr.val)
        curr = curr.next
    curr = head
    while curr:                         # 第二趟：连 next 与 random
        mapping[curr].next = mapping.get(curr.next)
        mapping[curr].random = mapping.get(curr.random)
        curr = curr.next
    return mapping[head]
```

> `mapping.get(...)` 在指向 `None` 时返回 `None`，天然处理空指针。

---

## 四、复杂度深度剖析

| 解法 | 时间 | 空间 | 说明 |
|------|------|------|------|
| **节点交织** | $O(n)$ | $O(1)$ | 三趟线性遍历，不用额外字典（不计返回链表）。进阶最优。 |
| 哈希表 | $O(n)$ | $O(n)$ | 字典存 `n` 对映射。代码更短、更易写对。 |

> 面试中先讲哈希法保底，再给出 $O(1)$ 空间的交织法展示功底。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空链表**：返回 `None`。两种解法开头都要判 `head is None`。
2. **random 指向自己或 None**：哈希法用 `.get` 自动处理 `None`；交织法用 `if cur.random` 跳过空。
3. **相同值的不同节点**：必须按**节点身份**复制，不能按值。哈希法以节点对象为键、交织法靠位置对应，都正确（测试用 `[3,3,3]` 验证）。
4. **交织法忘记拆分恢复原链表**：会破坏输入并留下交织残留，是该解法最大坑。
5. **拆分时的空指针**：最后一组 `copy.next` 可能为 `None`，需 `copy.next.next if copy.next else None` 防 `AttributeError`。

### 🔍 面试官可能的追问（Follow-up）

1. **「为什么交织法能省掉哈希表？」**
   → 因为"原节点的拷贝永远紧跟其后"这一**结构不变式**，等价地编码了"原→新"的映射，无需额外存储。

2. **「如果不允许修改原链表结构呢？」**
   → 那只能用哈希表法（交织法会临时改动原链表，虽最后恢复，但过程中改了）。

3. **「能否用递归 + 记忆化？」**
   → 可以：`dfs(node)` 返回拷贝，用字典记忆已拷贝节点，避免环引用导致无限递归。本质和哈希法等价。

### 🔗 关联题目

- **LeetCode 133** 克隆图（同样用哈希表处理任意指针 + 环）
- **LeetCode 2** 两数相加（构建新链表，见 `leetcode_2_add_two_numbers.md`）
- **LeetCode 21** 合并两个有序链表（链表节点拼接，见 `leetcode_21_merge_two_sorted_lists.md`）
