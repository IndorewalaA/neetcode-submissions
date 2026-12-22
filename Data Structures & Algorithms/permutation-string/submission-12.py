class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # s1: small string
        # s2: large string
        # check if perm of s1 in s2
        # prob use a dict
        # window: increase if part of dict
        # broken when the dict of current is > than the one of s1
        s1dict = defaultdict(int)
        for letter in s1:
            s1dict[letter] += 1
        currdict = defaultdict(int)
        l = 0
        for r in range(len(s2)):
            currdict[s2[r]] += 1
            while currdict[s2[r]] > s1dict[s2[r]]:
                currdict[s2[l]] -= 1
                l += 1
                print(currdict)
            if currdict == s1dict:
                return True
        return False