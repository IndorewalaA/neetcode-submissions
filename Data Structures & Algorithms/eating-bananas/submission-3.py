class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles[i] number of bananas in ith piles
        # integer h, number of hours you have to eat all the bananas
        # choose rate of k bananas/hr 
        # each hour, pick one pile and eat k bananas or entire pile if <
        # wait till another hour to start another
        # min integer k such that you can eat all the bananas within h hours
        lo, hi = 1, max(piles)
        while lo <= hi:
            mid = (lo + hi) // 2
            curr = 0
            for entry in piles:
                curr += -(entry // -mid)
            if curr <= h:
                hi = mid - 1
            elif curr > h:
                lo = mid + 1
        return lo