class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # valid anagram
        dicts = defaultdict(int)
        dictt = defaultdict(int)
        for letter in s:
            dicts[letter] += 1
        for letter in t:
            dictt[letter] += 1
        if dictt == dicts:
            return True
        return False