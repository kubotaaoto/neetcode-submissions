class Solution:
    def isValid(self, s: str) -> bool:
        closeAndOpen = {")" : "(",
                       "}" : "{",
                       "]" : "["}
        stack = []

        for c in s:
            if c in closeAndOpen:
                if not stack or closeAndOpen[c] != stack[-1]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        return not stack



