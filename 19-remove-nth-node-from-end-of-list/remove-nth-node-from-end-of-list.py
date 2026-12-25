# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        if head is None:
            return None
        count=0
        temp=head
        while temp:
            temp=temp.next
            count+=1
        if n!=count:
            d=count-n
            temp=head
            while d>1:
                temp=temp.next
                d-=1
            temp.next=temp.next.next
            return head
        else:
            head=head.next
            return head