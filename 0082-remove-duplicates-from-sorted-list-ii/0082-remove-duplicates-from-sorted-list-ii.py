class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        curr = head
        prev = dummy

        while curr:
            if curr.next and curr.val == curr.next.val:
                x = curr.val

                while curr and curr.val == x:
                    curr = curr.next

                prev.next = curr
            else:
                prev = curr
                curr = curr.next

        return dummy.next
