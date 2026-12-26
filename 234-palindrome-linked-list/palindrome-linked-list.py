# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        if head is None:
            return True
        lis=[]
        temp=head
        while temp:
            lis.append(temp.val)
            temp=temp.next
        l=0
        r=len(lis)-1
    
        while l<=len(lis)//2:
            if lis[l]==lis[r]:
                l+=1
                r-=1
            else:
                return False
        return True
        
        