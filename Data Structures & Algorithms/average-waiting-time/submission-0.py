class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        totals = []
        curr = 0
        for start, time in customers:
            curr = max(curr, start)
            end = curr + time
            waiting = end - start
            totals.append(waiting)
            curr = end
        
        return sum(totals)/len(totals)
