class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        l, r = 0, len(s) - 1
        for i in range(len(s) - 1, -1, -1):
            if s[l].isalnum() and s[r].isalnum():
                if s[l] == s[r]:
                    l += 1
                    r -= 1
                else:
                    return False
            else:
                if not s[l].isalnum():
                    l += 1
                else:
                    r -= 1
        return True