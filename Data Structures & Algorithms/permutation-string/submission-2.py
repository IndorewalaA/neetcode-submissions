class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # two strings, s1, s2
        # return true if s2 has permutation of s1
        # false otherwise
        
        # turn s1 into a dict
        # iterate through s2,
        # if theres an entry, delete it
        s1dict = defaultdict(int)
        for letter in s1:
            s1dict[letter] += 1
        s2dict = defaultdict(int)
        l = 0
        for r in range(len(s2)):
            # whats the window? 
            # expands as long as the characters are in dict
            # if count goes over than the count, shrink 
            s2dict[s2[r]] += 1  
            while (s2dict[s2[r]] > s1dict[s2[r]]):
                s2dict[s2[l]] -= 1
                l += 1
            if s2dict == s1dict: 
                return True
        return False