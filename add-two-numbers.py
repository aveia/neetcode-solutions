# add two numbers
# https://neetcode.io/problems/add-two-numbers/question
# code by aveia@github

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        new_list, prev_node = None, None

        while l1 or l2:
            s = carry
            s += l1.val if l1 else 0
            s += l2.val if l2 else 0
            digit = s % 10
            carry = s // 10

            node = ListNode(digit)
            if prev_node:
                prev_node.next = node
            else:
                new_list = node
            prev_node = node

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        if carry:
            node = ListNode(carry)
            prev_node.next = node

        return new_list
