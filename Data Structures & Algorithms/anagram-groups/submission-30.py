class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # given an array of strings strs, group all anagrams
        sets = defaultdict(list)
        for i in range(len(strs)):
            sorted_str = "".join(sorted(strs[i]))
            sets[sorted_str].append(strs[i])
        answers = []
        for val in sets.values():
            answers.append(val)
        return answers