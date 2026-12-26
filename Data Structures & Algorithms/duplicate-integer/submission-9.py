class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # contains duplicate
        # given an array, return true if any value apepars > 1
        appearances = set()
        for num in nums:
            if num in appearances:
                return True
            else:
                appearances.add(num)
        return False