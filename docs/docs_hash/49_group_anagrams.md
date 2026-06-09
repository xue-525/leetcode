# LeetCode 49 · 字母异位词分组

## 题目描述

给你一个字符串数组，将其中所有**字母异位词**分组后返回。

**示例：**

```
输入：["eat","tea","tan","ate","nat","bat"]
输出：[["bat"],["nat","tan"],["ate","eat","tea"]]
```

---

## 什么是字母异位词？

两个字符串互为字母异位词（Anagram），当且仅当它们**包含完全相同的字母，且每个字母出现次数相同**，只是排列顺序不同。

```
"eat" 和 "tea"  → 同样包含 e/a/t 各一个 → 互为异位词
"tan" 和 "nat"  → 同样包含 t/a/n 各一个 → 互为异位词
"bat"           → 独占一组
```

---

## 代码讲解

```python
import collections

class solution(object):
    def groupAnagrams(self, strs):
        mp = collections.defaultdict(list)       # ①
        for st in strs:
            key = "".join(sorted(st))            # ②
            mp[key].append(st)                   # ③
        return list(mp.values())                 # ④

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
sol = solution()
print(sol.groupAnagrams(strs))
```

### ① `collections.defaultdict(list)`

普通 `dict` 在访问不存在的 key 时会抛 `KeyError`。  
`defaultdict(list)` 会在 key 不存在时自动初始化为空列表 `[]`，省去手动判断。

```python
# 普通 dict 需要这样写：
if key not in mp:
    mp[key] = []
mp[key].append(st)

# defaultdict 直接写：
mp[key].append(st)   # key 不存在时自动创建 []
```

### ② `"".join(sorted(st))` — 生成"签名" key

**核心思想：互为异位词的字符串，排序后结果完全相同。**

```
sorted("eat") → ['a', 'e', 't'] → "".join(...) → "aet"
sorted("tea") → ['a', 'e', 't'] → "".join(...) → "aet"
sorted("tan") → ['a', 'n', 't'] → "".join(...) → "ant"
```

`"eat"` 和 `"tea"` 排序后都是 `"aet"`，所以它们会被归入同一组。

### ③ `mp[key].append(st)` — 分组存储

以排序后的字符串为 key，把原始字符串追加到对应的列表中。

```
执行过程：
  "eat" → key="aet" → mp = {"aet": ["eat"]}
  "tea" → key="aet" → mp = {"aet": ["eat", "tea"]}
  "tan" → key="ant" → mp = {"aet": ["eat", "tea"], "ant": ["tan"]}
  "ate" → key="aet" → mp = {"aet": ["eat", "tea", "ate"], "ant": ["tan"]}
  "nat" → key="ant" → mp = {"aet": [...], "ant": ["tan", "nat"]}
  "bat" → key="abt" → mp = {"aet": [...], "ant": [...], "abt": ["bat"]}
```

### ④ `list(mp.values())` — 返回结果

`mp.values()` 返回所有分组列表的视图，转成 `list` 后即为最终答案。

---

## 知识点总结

### 1. 哈希表（Hash Map）

本题的核心数据结构是**哈希表**，用于将字符串按"签名"分组。

| 操作 | 平均时间复杂度 |
|------|--------------|
| 插入 key-value | O(1) |
| 查找 key | O(1) |

哈希表通过哈希函数将 key 映射到内存地址，实现近似 O(1) 的查找和插入。Python 中的 `dict` 和 `defaultdict` 都是哈希表的实现。

### 2. 排序作为"特征提取"（Signature / Canonical Form）

将字符串排序后的结果作为该字符串的**唯一标识（canonical form）**，是处理异位词问题的经典技巧。

> 同一组异位词 → 排序后相同 → 映射到同一个 key → 自然归为一组

### 3. `collections.defaultdict`

Python 标准库 `collections` 模块提供的字典子类，初始化时传入一个**工厂函数**，当访问不存在的 key 时自动调用该函数生成默认值。

#### 为什么需要它？

普通 `dict` 访问不存在的 key 会直接报错：

```python
d = {}
d["a"].append(1)   # KeyError: 'a'
```

`defaultdict` 解决了这个问题：key 不存在时，自动用工厂函数创建默认值，再执行操作。

#### 语法

```python
from collections import defaultdict

d = defaultdict(工厂函数)
```

**工厂函数**是一个无参数的可调用对象，每次需要默认值时都会被调用一次。

#### 常见用法

```python
from collections import defaultdict

# 1. defaultdict(list) — 默认值为空列表 []
d = defaultdict(list)
d["fruits"].append("apple")
d["fruits"].append("banana")
d["vegs"].append("carrot")
print(d)  # defaultdict(<class 'list'>, {'fruits': ['apple', 'banana'], 'vegs': ['carrot']})

# 2. defaultdict(int) — 默认值为 0，常用于计数
d = defaultdict(int)
for ch in "hello":
    d[ch] += 1
print(d)  # defaultdict(<class 'int'>, {'h': 1, 'e': 1, 'l': 2, 'o': 1})

# 3. defaultdict(set) — 默认值为空集合 set()
d = defaultdict(set)
d["a"].add(1)
d["a"].add(2)
d["a"].add(1)   # 集合自动去重
print(d)  # defaultdict(<class 'set'>, {'a': {1, 2}})
```

#### 与普通 dict 的对比

| | `dict` | `defaultdict` |
|---|---|---|
| 访问不存在的 key | 抛 `KeyError` | 自动创建默认值 |
| 手动初始化 | 需要 `if key not in d` | 不需要 |
| 本质 | 内置字典 | `dict` 的子类，行为完全兼容 |

#### 注意事项

`defaultdict` 只在**读取/写入不存在的 key** 时触发默认值创建，`in` 判断不会触发：

```python
d = defaultdict(list)
print("x" in d)   # False，不会创建 key
print(d["x"])     # []，这里才创建，d 现在有了 key "x"
print("x" in d)   # True
```

### 4. Python 内置函数 `sorted()`

`sorted(iterable)` 返回一个**新的已排序列表**，不修改原对象。字符串是可迭代对象，排序后得到字符列表，再用 `"".join()` 拼回字符串。

```python
sorted("eat")        # ['a', 'e', 't']
"".join(['a','e','t'])  # "aet"
```

---

## 复杂度分析

设字符串数组长度为 n，最长字符串长度为 k。

| | 复杂度 |
|---|---|
| 时间复杂度 | O(n · k log k)，对每个字符串排序耗时 O(k log k) |
| 空间复杂度 | O(n · k)，哈希表存储所有字符串 |

### 优化方案：字符计数替代排序

排序是 O(k log k)，若改用 26 个字母的计数元组作 key，可降至 O(k)：

```python
def groupAnagrams(self, strs):
    mp = collections.defaultdict(list)
    for st in strs:
        count = [0] * 26
        for c in st:
            count[ord(c) - ord('a')] += 1
        mp[tuple(count)].append(st)
    return list(mp.values())
```

---

## 相关题目

- [LeetCode 242. 有效的字母异位词](https://leetcode.cn/problems/valid-anagram/) — 判断两个字符串是否互为异位词（本题的基础版）
- [LeetCode 438. 找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) — 滑动窗口 + 字符计数
