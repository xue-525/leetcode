# LeetCode 76 - 最小覆盖子串（Minimum Window Substring）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 76 |
| 难度 | 🔴 Hard |
| 标签 | 哈希表、字符串、滑动窗口 |

给定字符串 `s` 和 `t`，返回 `s` 中**涵盖 `t` 所有字符（含重复数量）**的**最小子串**；不存在则返回 `""`。

> **核心本质**：这是**变长滑动窗口的集大成者**——经典的"**右扩到满足条件，再左缩求最优**"框架。难点在于如何 $O(1)$ 地判断"窗口是否已覆盖 `t`"：用一个 `need` 词频表 + 一个 `missing` 计数器，把"覆盖判定"维护成增量更新，从而整体 $O(\lvert s\rvert)$。一句话——**右扩满足、左缩最优，用 `missing` 计数器 O(1) 判覆盖**。

**示例：**
```
输入：s = "ADOBECODEBANC", t = "ABC"
输出："BANC"
```

---

## 二、核心知识点突破

### 1. 变长滑动窗口的通用框架

求"满足某条件的最小/最大连续区间"，模板是：

```
right 不断右移扩张窗口
当窗口满足条件时：
    更新答案（这里是更新最小长度）
    left 右移收缩窗口，直到条件不再满足
```

本题的"条件"是：**窗口包含了 `t` 的所有字符及足够数量**。

### 2. 如何 O(1) 判断"窗口覆盖 t"？—— `need` + `missing`

- `need[c]`：窗口**还差几个**字符 `c` 才能满足 `t`。初始 `need = Counter(t)`。
  - 当窗口加入字符 `c` 时 `need[c] -= 1`；移出时 `need[c] += 1`。
  - 不在 `t` 中的字符会让 `need[c]` 变成负数，**无害**（表示"多余的富裕量"）。
- `missing`：窗口**总共还差几个**有效字符（含重复），初始 `missing = len(t)`。
  - 加入字符 `c` 时，**仅当 `need[c] > 0`**（说明这个 `c` 是真正还缺的）才 `missing -= 1`。
  - `missing == 0` ⟺ 窗口已完整覆盖 `t`。

用单个整数 `missing` 代替"每次比较两张词频表"，把覆盖判定降到 $O(1)$。

### 3. 收缩时的对称操作

当 `missing == 0`，进入收缩循环：先用当前窗口更新最小答案，再移出 `s[left]`：

```python
need[s[left]] += 1
if need[s[left]] > 0:    # 移出的是 t 真正需要的字符 -> 窗口不再完整
    missing += 1
left += 1
```

注意判断 `need[s[left]] > 0`：只有当移出后该字符**重新变成"缺口"**时，才让 `missing` 加回，窗口随之失去覆盖、退出收缩。

### 4. 为什么 `need[c] > 0` 是判定有效字符的关键？

`need[c]` 可能为负（窗口里这个字符富余）。加入字符时只有 `need[c] > 0` 才算"填上了一个真实缺口"；同理移出时 `need[c] > 0` 才算"重新欠下一个"。这套基于符号的判断，正确处理了"`t` 中重复字符"和"`s` 中多余字符"两种情况。

---

## 三、最优解法思路（Python3）

### 人类思考过程 → 代码逻辑

1. 边界：`s`、`t` 为空或 `len(s) < len(t)` 直接返回 `""`。
2. `need = Counter(t)`，`missing = len(t)`，`left = 0`，记录最优 `best_left/best_len`。
3. `right` 扩张：`need[ch]>0` 则 `missing -= 1`，再 `need[ch] -= 1`。
4. 当 `missing == 0`：更新最小窗口，然后移出 `s[left]`、必要时 `missing += 1`、`left += 1`，循环收缩。
5. 返回记录的最小子串（无则 `""`）。

### 代码

```python
from collections import Counter
from typing import Dict


def min_window(s: str, t: str) -> str:
    if not s or not t or len(s) < len(t):
        return ""

    need: Dict[str, int] = Counter(t)   # 还需要的字符及数量
    missing = len(t)                    # 还差多少个字符（含重复）才覆盖 t
    left = 0
    best_left, best_len = 0, float("inf")

    for right, ch in enumerate(s):
        if need[ch] > 0:                # ch 是真正还缺的字符
            missing -= 1
        need[ch] -= 1                   # 非 t 字符会变负，无害

        while missing == 0:             # 窗口已覆盖 t，尝试收缩求最小
            if right - left + 1 < best_len:
                best_left, best_len = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:       # 移出后重新缺这个字符
                missing += 1
            left += 1

    return "" if best_len == float("inf") else s[best_left:best_left + best_len]
```

---

## 四、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(\lvert s\rvert + \lvert t\rvert)$ | 构建 `need` 是 $O(\lvert t\rvert)$；`left`、`right` 各自单调走过 `s` 一遍，每步 $O(1)$ 增量维护，合计 $O(\lvert s\rvert)$。 |
| **空间** | $O(\lvert\Sigma\rvert)$ | `need` 哈希表的键数被字符集大小限制（如 ASCII 常数级）。 |

> 用 `missing` 整数计数器替代"每步比较两张完整词频表"，是把复杂度从 $O(\lvert s\rvert \cdot \lvert\Sigma\rvert)$ 降到 $O(\lvert s\rvert)$ 的关键优化。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **`t` 比 `s` 长 / 无解**：`s="a", t="aa"` 返回 `""`。靠 `best_len == inf` 判定无解。
2. **`t` 含重复字符**：`s="aa", t="aa"` 需返回 `"aa"`，必须计数而非仅判存在——`missing` 用 `len(t)` 而非"不同字符数"正是为此。
3. **`s` 含大量无关字符**：`need` 变负来吸收多余字符，不能用 `need[c] == 0` 误判覆盖。
4. **更新答案的时机**：必须在 `missing == 0` 的收缩循环**内**、移出 `left` **之前**更新最小窗口，否则会错过最优解或记录到非法窗口。
5. **空 `t`**：按约定返回 `""`（开头边界已拦截）。

### 🔍 面试官可能的追问（Follow-up）

1. **「如果字符集很大（如 Unicode）会影响复杂度吗？」**
   → 用哈希表时空间是 $O(\lvert t\text{ 的不同字符}\rvert)$，与字符集理论上界无关，依然高效；用定长数组则需注意字符集大小。

2. **「要求返回所有长度最小的覆盖子串呢？」**
   → 记录最小长度后再扫一遍，或在收缩时把等于当前最小长度的窗口都收集起来。

3. **「和 LeetCode 438 / 567 有何异同？」**
   → 438/567 是**定长**窗口（找 `p` 的异位词，长度固定 `len(p)`）；本题是**变长**窗口（覆盖即可、求最短），是同一滑动窗口家族里更难的一档。

### 🔗 关联题目

- **LeetCode 3** 无重复字符的最长子串（变长窗口求最长，见 `../docs_sliding_window/leetcode_3_longest_substring_without_repeating.md`）
- **LeetCode 438** 找到所有字母异位词（定长窗口，见 `../docs_sliding_window/leetcode_438_find_all_anagrams.md`）
- **LeetCode 567** 字符串的排列（定长窗口判存在）
- **LeetCode 239** 滑动窗口最大值（同属"子串/窗口"专题，见 `leetcode_239_sliding_window_maximum.md`）
