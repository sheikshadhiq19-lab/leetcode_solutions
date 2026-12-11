class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        c=0
        while tickets[k]>0:
            for i in range(len(tickets)):
                if tickets[i]!=0:
                   tickets[i]-=1
                   c+=1
                   if tickets[k]==0:
                      return c
        return c
        