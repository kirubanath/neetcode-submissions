class Solution:
    def reverseBits(self, n: int) -> int:
        
        bin_rep = bin(n)[2:]
        bin_rep = "0"*(32-len(bin_rep)) + bin_rep

        return int(bin_rep[::-1],2)
