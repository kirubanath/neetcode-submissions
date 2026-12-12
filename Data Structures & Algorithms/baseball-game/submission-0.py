class Solution:
    def calPoints(self, operations: List[str]) -> int:
        scores = []
        out = 0

        for s in operations:
            if s == "+":
                score = scores[-1]+scores[-2]
                scores.append(score)
            elif s == "D":
                score = scores[-1]*2
                scores.append(score)
            elif s == "C":
                score = -1* scores.pop()
            else:
                score = int(s)
                scores.append(int(s))
            
            out+=score
        return out


        
            
