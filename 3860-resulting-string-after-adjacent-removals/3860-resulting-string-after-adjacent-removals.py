class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for char in s:
            code = ord(char)
            if stack:
                top_code = ord(stack[-1])
                if (top_code - code) % 26 == 1 or (code - top_code) % 26 == 1:
                    stack.pop()
                    continue
            stack.append(char)
        return "".join(stack)