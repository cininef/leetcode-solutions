# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #理解return：none: no cycle；cycle开始的地方node
        slow,fast = head,head
        #m1:快慢指针
        while fast and fast.next:
            #这样子可以确保进去啦cycle 只要fast slow都在cycle里面没区别 绕几圈
            fast = fast.next.next
            slow = slow.next
            #index开始思考 有什么特性
            #撞上的地方 肯定有特别之处
            if slow == fast:
                p=head
                while p!=slow:
                    p=p.next
                    slow=slow.next
                return p
        return None
#head 走到入口的距离 a = 相遇点往前走回到入口的距离（可能多绕几圈）。
'''
# ① 速度差：找中点 / 判断环 / 环入口
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow == fast:            # 🔧 只有找环时才写
        # 141：return True
        # 142：找入口 ↓
        p = head
        while p != slow:
            p = p.next
            slow = slow.next
        return p
# 循环结束
# 876：return slow（中点）
# 141：return False ／ 142：return None（没有环）

# ② 距离差：删除倒数第 n 个（19）
dummy = ListNode(0, head)
slow = fast = dummy
for _ in range(n + 1):          # fast 先走 n+1 步
    fast = fast.next
while fast:                     # 一起走，直到 fast 是 None
    slow = slow.next
    fast = fast.next
slow.next = slow.next.next      # slow 在前一个，用模版 1 删除
return dummy.next
'''