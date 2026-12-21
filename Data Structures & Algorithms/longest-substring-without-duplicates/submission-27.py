class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # string s
        # lenght of longest substring without duplicate characeters
        # sliding window
        # window: substring that has no duplicate characters
        # when it is broken -> while l is equal to r?
        # use set to keep track of duplicates
        best = 0
        dupes = set()
        l = 0
        for r in range(len(s)):
            while s[r] in dupes:
                dupes.remove(s[l])
                l += 1
            dupes.add(s[r])
            best = max(best, r - l + 1)
        return best
            