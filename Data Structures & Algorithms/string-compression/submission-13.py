class Solution:
    def compress(self, chars: List[str]) -> int:
        # chars
        # begin w empty string s:
        # for each group of consec repeating chars:
        #   if length is 1 append to self
        #   else: append the character followed by the group's length
        last = None
        count = 0
        indexofchange = 0
        for i, char in enumerate(chars):
            if last != char and i != 0:
                chars[indexofchange] = last
                indexofchange += 1
                if count != 1:
                    count_str = str(count)
                    for num in count_str:
                        chars[indexofchange] = num
                        indexofchange += 1
                count = 0
            last = char
            count += 1
        chars[indexofchange] = last
        indexofchange += 1
        if count != 1:
            count_str = str(count)
            for num in count_str:
                chars[indexofchange] = num
                indexofchange += 1
            count = 0
        return indexofchange

