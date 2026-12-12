"""
Have a sliding window that only leaves out k elements from the end! 
sum of what is left out is the sum at the window position!!
just get the max
"""
class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        wsize = len(cardPoints) - k

        # We end up picking all the cards
        if not wsize:
            return sum(cardPoints)
        
        maxpoints = 0
        j = wsize

        while j <= len(cardPoints):
            print(cardPoints[:j-wsize],cardPoints[j:])
            points = sum(cardPoints[:j-wsize]+cardPoints[j:])
            maxpoints = max(points,maxpoints)
            j+=1
        
        return maxpoints

        
        