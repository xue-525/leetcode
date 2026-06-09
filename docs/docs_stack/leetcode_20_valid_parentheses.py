"""
LeetCode 20 - 有效的括号（Valid Parentheses）

只含 ()[]{}，判断是否正确闭合嵌套。栈的经典应用。
示例："()[]{}" -> True ；"([)]" -> False
"""


# ---------------------------------------------------------------------------
# 方法一（最优）：栈
# 时间 O(n)，空间 O(n)
# ---------------------------------------------------------------------------
def is_valid(s: str) -> bool:
    if len(s) % 2 == 1:
        return False
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：反复消除相邻匹配对
# 时间 O(n^2)，空间 O(n)
# ---------------------------------------------------------------------------
def is_valid_replace(s: str) -> bool:
    prev = None
    while prev != s:
        prev = s
        s = s.replace('()', '').replace('[]', '').replace('{}', '')
    return s == ''


if __name__ == "__main__":
    cases = [
        ("()", True), ("()[]{}", True), ("(]", False),
        ("([)]", False), ("{[]}", True), ("(", False),
        (")", False), ("", True),
    ]
    for s, expected in cases:
        r1 = is_valid(s)
        r2 = is_valid_replace(s)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} '{s}' -> {r1}")
