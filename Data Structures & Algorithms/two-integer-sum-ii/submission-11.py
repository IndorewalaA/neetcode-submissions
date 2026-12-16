class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        for i in range(0, len(numbers) - 1, 1):
            if target - numbers[l] > numbers[r]:
                l += 1
            elif target - numbers[l] < numbers[r]:
                r -= 1
            else:
                return [l + 1, r + 1]
        