class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:

        dummy = ListNode(-6000)

        # insert the first element
        dummy.next = head
        head = head.next
        dummy.next.next = None
        tail = dummy.next                   # the last (biggest) node of the sorted list

        while head:
            insert = dummy
            while insert:
                if tail.val <= head.val:    # shortcut: head is the new biggest
                    tail.next = head        # append at the tail, no scan needed
                    head = head.next
                    tail = tail.next        # the appended node is the new tail
                    tail.next = None
                    break
                elif insert.next.val >= head.val:   # otherwise find the spot, as before
                    temp = head.next
                    head.next = insert.next
                    insert.next = head
                    head = temp
                    break               # tail stays the same: it is still the biggest
                insert = insert.next

        return dummy.next