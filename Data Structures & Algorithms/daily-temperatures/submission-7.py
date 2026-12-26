class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # array of temperatures
        # temp[i] = daily temp on ith day
        # result where result[i] is num of days after the ith day
        

        # pseudocode: 
        # go through temp
        # for each element in temp:
        # pop the last element in the stack, add the distance to result (ONLY IF GREATER)
        # store into a stack
        results = [0] * len(temperatures)
        stack = []
        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                last = stack.pop()
                results[last] = i - last
            stack.append(i)
        return results