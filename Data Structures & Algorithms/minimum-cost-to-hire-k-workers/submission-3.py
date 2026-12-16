class Solution:
    def mincostToHireWorkers(self, quality: List[int], wage: List[int], k: int) -> float:
        
        # First get the unit rate per quality and sort it in asc order
        # We use negative quality so that we can use it inside max heap
        quality_rate = [(-x[1],x[0]/x[1]) for x in  zip(wage,quality)]
        quality_rate.sort(key = lambda x:x[1])

        window = quality_rate[:k]
        
        # We need max heap
        heapq.heapify(window)

        # wage
        max_rate      = quality_rate[k-1][1]
        total_quality = -1 * sum([x[0] for x in window])
        min_wage      = max_rate*total_quality

        # Now move the window, pop the max quality and update the min wage
        for i in range(k,len(quality)):
            # if the incoming quality is higher -> no need to even check!
            if quality_rate[i][0] < window[0][0]:
                continue

            # pop the maximum quality
            prev_max_quality,_ = heapq.heappop(window)
            prev_max_quality = -1* prev_max_quality
            cur_new_quality  = -1 * quality_rate[i][0]
            
            # new total quality
            total_quality = total_quality - prev_max_quality + cur_new_quality

            # cur maximum rate
            max_rate = quality_rate[i][1]

            # min wage
            min_wage = min(min_wage, max_rate*total_quality)

            # add the new quality to heap
            heapq.heappush(window,quality_rate[i])
        
        return min_wage

        
