class Solution:
    def isValid(self, s: str) -> bool:
        closeAndOpen = {")" : "(",
                       "}" : "{",
                       "]" : "["}
        stack = []

        for c in s:
            if c in closeAndOpen:
                if stack and closeAndOpen[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return not stack

