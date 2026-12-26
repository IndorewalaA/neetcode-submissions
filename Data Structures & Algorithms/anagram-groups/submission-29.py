class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # given an array of strings strs, group all anagrams
        sets = {}
        for word in strs:
            word_sort = "".join(sorted(word))
            if word_sort in sets:
                sets[word_sort].append(word)
            else:
                sets[word_sort] = []
                sets[word_sort].append(word)
        ans = []
        for val in sets.values():
            ans.append(val)
        return ans
