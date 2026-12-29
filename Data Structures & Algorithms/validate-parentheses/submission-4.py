class Solution:
    def isValid(self, s: str) -> bool:
        # neetcode solution
        preset = {  # dictionary, key -> closing bracket, value -> opening bracket
            "}": "{",
            "]": "[",
            ")": "("
        }
        stack = []

        for c in s:
            if c in preset: # if c is a closing bracket
                # if stack is not empty, and peek of stack is its corresponding opening bracket, 
                # pop from stack
                if stack and stack[-1] == preset[c]:
                    stack.pop()
                else:   # mismatch in brackets, so return False
                    return False
            else:   # if c isnt a closing bracket, then its an opening bracket, so append to stack
                stack.append(c)
        
        return not stack    # if stack is empty, then its a valid string! if not, then its False