# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        mid = head
        fast = head
        while fast:
            if fast.next:
                fast = fast.next.next
            else:
                break
            
            mid = mid.next
        
        prev = None
        mid = mid
        while mid:
            temp = mid.next
            mid.next = prev
            prev = mid
            mid = temp
        
        tail = prev
        front = head
        i = 1
        while tail and tail.next:
            front_next = front.next
            tail_next = tail.next

            front.next = tail
            tail.next = front_next

            front = front_next
            tail = tail_next
            



            

        