class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {')': '(', ']': '[', '}': '{'}

        for char in s:
            if char in '([{':
                stack.append(char)
            elif not stack or stack[-1] != matching[char]:
                return False
            else:
                stack.pop()

        return not stack
        