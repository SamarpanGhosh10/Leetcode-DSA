class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev=None
        temp=head

        while temp!=None:
            front=temp.next
            temp.next=prev
            prev=temp
            temp=front
        
        return prev
        