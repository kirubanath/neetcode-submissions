class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        l,r = 0,len(cardPoints)-k-1
        res = sum(cardPoints[:l])+sum(cardPoints[r+1:])
        maxtotal = res

        while r < len(cardPoints)-1:
            l+=1
            r+=1

            res = res + cardPoints[l-1] - cardPoints[r]
            maxtotal = max(maxtotal,res)

        return maxtotal 

         