# LeetCode 283 · 移动零

## 题目描述

给定一个数组 `nums`，将所有 `0` 移动到数组末尾，同时**保持非零元素的相对顺序不变**。

**要求：必须在原数组上操作，不能新建数组。**

**示例：**

```
输入：nums = [0, 1, 0, 3, 12]
输出：[1, 3, 12, 0, 0]

输入：nums = [0]
输出：[0]
```

---

## 题意理解

用一个具体例子说明：

```
原数组：[0, 1, 0, 3, 12]
         ↑        ↑
         这两个 0 要挪到末尾

目标：  [1, 3, 12, 0, 0]
         非零元素顺序不变   末尾补零
```

两个关键约束：
1. 非零元素的**相对顺序**不能变（1、3、12 的先后顺序保持）
2. **原地修改**，不能 `return` 一个新数组

---

## 解题思路：双指针

用两个指针 `slow` 和 `fast`：

- `fast` 负责**扫描**整个数组，逐个检查每个元素
- `slow` 负责**标记**下一个非零元素应该放的位置

规则：`fast` 遇到非零元素时，把它放到 `slow` 的位置，`slow` 前进一步。

```
初始：slow=0, fast=0
nums = [0, 1, 0, 3, 12]

fast=0: nums[0]=0，跳过，slow 不动
fast=1: nums[1]=1，非零 → 放到 slow=0 的位置，slow→1
fast=2: nums[2]=0，跳过，slow 不动
fast=3: nums[3]=3，非零 → 放到 slow=1 的位置，slow→2
fast=4: nums[4]=12，非零 → 放到 slow=2 的位置，slow→3

此时：nums = [1, 3, 12, 3, 12]，slow=3
最后把 slow 之后的位置全部填 0：
结果：[1, 3, 12, 0, 0]
```

---

## 代码

```python
class Solution(object):
    def moveZeroes(self, nums):
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow] = nums[fast]
                slow += 1
        # slow 之后的位置全部填 0
        for i in range(slow, len(nums)):
            nums[i] = 0

nums = [0, 1, 0, 3, 12]
sol = Solution()
sol.moveZeroes(nums)
print(nums)  # [1, 3, 12, 0, 0]
```

### 执行过程逐步演示

```
初始：[0, 1, 0, 3, 12]，slow=0

fast=0: nums[0]=0，跳过
  → [0, 1, 0, 3, 12]  slow=0

fast=1: nums[1]=1 ≠ 0，nums[slow]=nums[fast]
  → [1, 1, 0, 3, 12]  slow=1

fast=2: nums[2]=0，跳过
  → [1, 1, 0, 3, 12]  slow=1

fast=3: nums[3]=3 ≠ 0，nums[slow]=nums[fast]
  → [1, 3, 0, 3, 12]  slow=2

fast=4: nums[4]=12 ≠ 0，nums[slow]=nums[fast]
  → [1, 3, 12, 3, 12]  slow=3

补零 slow=3 之后：
  → [1, 3, 12, 0, 0]  ✓
```

---

## 知识点

### 1. 双指针（Two Pointers）

双指针是在数组/字符串上定义两个下标，分工协作解决问题的技巧。

**快慢指针模式（本题用法）：**

```
slow ← 指向"结果区"的末尾，即下一个有效元素应写入的位置
fast ← 负责遍历原数组，寻找满足条件的元素
```

快慢指针常见于：
- 移动零、移除元素（将满足条件的元素前移）
- 链表找中点、判断环
- 有序数组去重

### 2. 原地修改（In-place）

原地修改指**不申请额外数组**，直接在原数组上改写。

```python
# 不符合要求：新建了列表
result = [x for x in nums if x != 0]
result += [0] * nums.count(0)

# 符合要求：在 nums 本身上操作
slow = 0
for fast in range(len(nums)):
    if nums[fast] != 0:
        nums[slow] = nums[fast]
        slow += 1
```

原地修改的好处是**空间复杂度 O(1)**，不随输入规模增长额外内存。

### 3. 循环变量 `range(len(nums))`

`range(len(nums))` 生成从 `0` 到 `len(nums)-1` 的整数序列，用于按下标遍历数组。

```python
nums = [1, 2, 3]
for i in range(len(nums)):
    print(i, nums[i])
# 0 1
# 1 2
# 2 3
```

---

## 复杂度分析

| | 复杂度 | 说明 |
|---|---|---|
| 时间复杂度 | O(n) | `fast` 遍历一次数组，`slow` 最多走 n 步 |
| 空间复杂度 | O(1) | 只用了两个指针变量，原地修改 |

---

## 另一种写法：交换（swap）

每次遇到非零元素，直接与 `slow` 位置**交换**，省去最后补零的步骤：

```python
class Solution(object):
    def moveZeroes(self, nums):
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1
```

**对比：**

| | 覆盖写法 | 交换写法 |
|---|---|---|
| 写操作次数 | 非零元素个数 + 零的个数 | 非零元素个数 |
| 代码行数 | 稍多（需补零循环） | 更简洁 |
| 零很多时 | 补零开销大 | 更优 |

---

## 相关题目

- [LeetCode 27. 移除元素](https://leetcode.cn/problems/remove-element/) — 同样的快慢指针思路，移除指定值
- [LeetCode 26. 删除有序数组中的重复项](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/) — 快慢指针保留不重复元素
