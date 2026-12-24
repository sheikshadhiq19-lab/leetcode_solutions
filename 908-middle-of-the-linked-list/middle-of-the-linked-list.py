# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        c=1
        temp=head
        if head is None:
            return None
        while temp.next:
            temp=temp.next
            c+=1
        if c%2==0:
            l1=c//2 + 1
            temp=head
            while l1>1:
                temp=temp.next
                l1-=1
            return temp
        else:
            l2=c//2 + 1
            temp=head
            while l2>1:
                temp=temp.next
                l2-=1
            return temp

        

        