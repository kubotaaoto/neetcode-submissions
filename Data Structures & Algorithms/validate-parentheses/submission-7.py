class Solution:
    def isValid(self, s: str) -> bool:
        match = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        stack = []
        for c in s:
            if c in match.values():
                stack.append(c)
            else:
                if not stack:
                    return False
                open_bracket = stack.pop()
                if match[c] != open_bracket:
                    return False
        return not stack