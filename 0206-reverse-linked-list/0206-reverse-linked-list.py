# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        l=[]
        self.temp=head
        while self.temp!=None:
            l.append(self.temp.val)
            self.temp=self.temp.next
        
        self.temp=head
        l=l[::-1]

        for i in l:
            self.temp.val=i
            self.temp=self.temp.next
        return head
        