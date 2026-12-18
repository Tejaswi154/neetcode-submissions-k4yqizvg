# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        ls=[]
        curr=head
        while curr:
            ls.append(curr.val)
            curr=curr.next
        ls.pop(-n)
        dummy=ListNode(0)
        curr=dummy
        for val in ls:
            curr.next=ListNode(val)
            curr=curr.next
        return dummy.next


            


            


        