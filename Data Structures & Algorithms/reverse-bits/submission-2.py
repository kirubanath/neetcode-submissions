class Solution:
    def reverseBits(self, n: int) -> int:
        
        res = 0

        for i in range(32):
            # is bit at pos i set in n:
            mask = 1 << i
            if n&mask:

                # Then set the pos at 31-i in res!
                res = res | 1 << (31-i)
        return res

