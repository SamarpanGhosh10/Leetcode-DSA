class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        l = []
        temp = head

        while temp is not None:
            l.append(temp.val)
            temp = temp.next

        temp = head
        l = l[::-1]

        for i in l:
            temp.val = i
            temp = temp.next

        return head