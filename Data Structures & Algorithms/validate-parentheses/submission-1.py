class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        parantheses_map = {
            "(": ")",
            "{": "}",
            "[": "]"
        }


        for c in s:
            if len(stack) > 0 and c == parantheses_map.get(stack[-1]):
                stack.pop()
                continue
            stack.append(c)

        return False if len(stack)>0 else True
        