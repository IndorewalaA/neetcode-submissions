class MinStack:
    # implement a stack
    # supports push, pop, top, getMin
    def __init__(self):
        self.stack = [] 
        self.order = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.order.append(val)
        self.order.sort()


    def pop(self) -> None:
        val = self.stack.pop()
        self.order.remove(val)

    def top(self) -> int:
        return self.stack[-1]  

    def getMin(self) -> int:
        return self.order[0]
