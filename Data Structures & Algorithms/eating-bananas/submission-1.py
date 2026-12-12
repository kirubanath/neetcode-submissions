class Solution:
    def helper(self,piles, k,h):
        time = 0
        for pile in piles:
            time+= (pile//k) + (1 if pile%k else 0)
        
        if time <=h :
            return True

        return False

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)
        k = r

        while l<=r:

            speed = (l+r)//2

            if self.helper(piles,speed,h):
                k = speed
                r = speed-1
            else:
                l=speed+1
        
        return k



