class Solution:
    def makeGood(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack and ((stack[-1].isupper() and ch.islower() and stack[-1].lower() == ch) or 
                          (stack[-1].islower() and ch.isupper() and stack[-1] == ch.lower())):
                stack.pop()
            else:
                stack.append(ch)

        return "".join(stack)

