class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # given s, find length of longest substring w/o duplicate characters
        dupes = set()
        left = 0
        max_length = 0
        for right in range(len(s)):
            while s[right] in dupes:
                dupes.remove(s[left])
                left += 1
            dupes.add(s[right])
            max_length = max(max_length, right - left + 1)
        return max_length


