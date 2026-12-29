class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            # push to stack if its an opening bracket
            if s[i] in ['(', '[', '{']:
                stack.append(s[i])
            if s[i] in [')', ']', '}']:
                if not stack:   # stack is empty
                    return False
                # peek with stack[-1], pop with corresponding closing bracket
                if stack and (
                    (stack[-1] == '(' and s[i] == ')') or
                    (stack[-1] == '[' and s[i] == ']') or
                    (stack[-1] == '{' and s[i] == '}')
                ):
                    stack.pop()
                else:
                    return False
        
        if not stack:
            return True
        else:
            return False