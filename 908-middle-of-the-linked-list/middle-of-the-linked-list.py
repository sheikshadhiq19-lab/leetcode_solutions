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

        mid=c//2 + 1
        temp=head
        while mid>1:
            temp=temp.next
            mid-=1
        return temp
        

        

        