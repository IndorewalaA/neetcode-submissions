class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posspeed = []
        for i in range(len(position)):
            posspeed.append((position[i], speed[i]))
        posspeed.sort()
        stack = []
        for element in posspeed:
            time = (target - element[0]) / element[1]
            while stack and stack[-1] <= time:
                last = stack.pop()
                if last > time:
                    stack.append(last)
            stack.append(time)
        return len(stack)
