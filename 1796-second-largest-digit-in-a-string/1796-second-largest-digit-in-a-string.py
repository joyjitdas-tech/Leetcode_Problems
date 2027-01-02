class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        scd = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)
                if num > first:
                    scd = first
                    first = num
                elif num < first and num > scd:
                    scd = num
        return scd