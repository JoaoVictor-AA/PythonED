# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head is not None:
            searcher = head
        else:
            return None
        while searcher is not None:
            if searcher.next:
                if searcher.val == searcher.next.val:
                    if searcher.next.next:
                        searcher.next = searcher.next.next
                    else:
                        searcher.next = None
                        break
                else:
                    searcher = searcher.next
            else:
                searcher = None

        return head