class Solution:
    def romanToInt(self, s: str) -> int:
        # roman numerals represented by 7 different symbols
        # I 1 V 5 X 10 L 50 C 100 D 500 M 1000
        # ex III = 3
        # ex XLIX 
        vals = {
            "I": 1, "V": 5, "X": 10, 
            "L": 50, "C": 100, "D": 500, "M":1000
        } 
        i = len(s) - 1
        total = 0
        last = vals[s[-1]]
        while i != -1:
            if vals[s[i]] < last:
                total -= vals[s[i]]
            else:
                total += vals[s[i]]
            last = vals[s[i]]
            i -= 1
        return total