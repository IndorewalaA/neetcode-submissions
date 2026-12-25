class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # reverse polish notation
        if len(tokens) == 1:
            return int(tokens[0])
        stack = []
        ops = {"*", "/", "+", "-"}
        for t in tokens:
            if t in ops:
                elem1 = int(stack.pop())
                elem2 = int(stack.pop())
                ans = 0
                if t == "*":
                    ans = elem2 * elem1
                elif t == "/":
                    ans = elem2 / elem1
                elif t == "+":
                    ans = elem2 + elem1
                elif t == "-":
                    ans = elem2 - elem1
                stack.append(ans)
            else:
                stack.append(t)
        return int(stack[0])