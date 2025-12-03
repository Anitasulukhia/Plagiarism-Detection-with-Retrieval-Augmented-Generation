class Solution:
    def addTwoNumbers(self, node1: 'ListNode', node2: 'ListNode') -> 'ListNode':
        num1 = self._extract_number(node1)
        num2 = self._extract_number(node2)
        return self._to_linked_list(num1 + num2)

    def _extract_number(self, head):
        leading_zeros = 0
        value = 0
        cur = head
        while cur:
            if cur.val == 0 and value == 0:
                leading_zeros += 1
            value = value * 10 + cur.val
            cur = cur.next
        return self._reverse_and_prefix_zeros(value, leading_zeros)

    def _reverse_and_prefix_zeros(self, value, zeroes):
        rev = 0
        temp = value
        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp //= 10
        if zeroes:
            rev *= pow(10, zeroes)
        return rev

    def _to_linked_list(self, number):
        num_digits = self._digit_count(number)
        nodes = [None] * num_digits
        idx = 0
        nodes[idx] = number % 10
        list_head = ListNode(nodes[idx])
        number //= 10
        while number > 0:
            idx += 1
            nodes[idx] = number % 10
            ptr = list_head
            while ptr.next is not None:
                ptr = ptr.next
            ptr.next = ListNode(number % 10)
            number //= 10
        return list_head

    def _digit_count(self, integer):
        cnt = 1
        while integer // 10 > 0:
            cnt += 1
            integer //= 10
        return cnt