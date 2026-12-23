class Solution:
    def isValid(self, s: str) -> bool:
        # string s consistng of various brackets
        # every open bracket is clsoed by same type of bracket
        # open brackets are closed in correct order
        # every close bracket has a corresponding open bracket
        if len(s) % 2 != 0: 
            return False
        # stack: first in last out
        stack = []
        for bracket in s:
            if bracket == '(' or bracket == '[' or bracket == '{':
                stack.append(bracket)
                print(stack)
            else:
                if not stack:
                    return False
                if bracket == ')' and stack.pop() != '(':
                    return False
                elif bracket == ']' and stack.pop() != '[':
                    return False
                elif bracket == '}' and stack.pop() != '{':
                    return False
        if not stack:
            return True
        else: return False