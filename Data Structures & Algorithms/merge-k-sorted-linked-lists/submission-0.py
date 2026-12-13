# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        dummy = ListNode(0)
        curr = dummy
        while True:
            small = -1
            for i in range(len(lists)):
                if not lists[i]:
                    continue
                if small == -1 or lists[small].val > lists[i].val:
                    small = i
            if small == -1:
                break
            curr.next = lists[small]
            lists[small] = lists[small].next
            curr = curr.next
        return dummy.next
            


