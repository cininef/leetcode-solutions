# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        #非常明显 还是lp [l,,,,,r=l+k-1] rn
        #step1: define好 l,r段的swap最简单的交换操作
        #记得确保r后面是none 作为终止
        def reverse(l,r):
            prev,cur = l,l.next
            while cur:
                #原本 prev.next = cur;
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
        #step2回归主模版
        #换好内部之后 需要考虑lp和rn的问题 lp链接新头r，rn上界是旧头l
        #early exit, k=1 no reverse at all
        if k==1:
            return head

        dummy = ListNode(0,head)
        #l,r = None, None
        cur,lp,r = dummy,dummy,None
        #i作为一个counter 记录layer和k相关的 类似92
        i = 0
        m = 0
        #分析 一个组的共性 i=1,2,...k; (i-1)//k=mod
        while cur:
            if i == (m+1)*k:
                r = cur
                reverse(lp.next,r)
                lp.next = r
                lp = cur
                m += 1
            cur = cur.next
            i += 1
        #if break, cur is none and we need to check
        #lp still last in last pos
        lp.next = cur
        return dummy.next
            


'''linkedlist模版二：反转类=改变箭头的方向。（206、92、24、25）
核心：找到要反转的那一段[l,r]，标出它的前一个lp和后一个rn，先把这些节点存好，中间用最基础的反转，最后把两头接回去。'''

class Solution:
    def reverseKGroup(self, head, k):
        # ============ 反转函数：反转 l 到 r 这一段，返回新头 ============
        # ⚠️ 一定要写在调用之前
        def reverse(l, r):
            stop = r.next              # 先存：循环里 r.next 会被改掉
            prev, cur = None, l
            while cur != stop:         # 走过 r 就停
                nxt = cur.next         # 存
                cur.next = prev        # 转
                prev = cur             # 移
                cur = nxt              # 移
            return r                   # r 变成新头

        # ============ 第 1 步：加 dummy ============
        # head 可能会变；dummy 是永远不动的"第 0 个节点"
        dummy = ListNode(0, head)
        lp = dummy

        while True:
            # ============ 第 2 步：找 r（🔧 每题唯一不同的地方）============
            # lp 已经站在这一段的前一个；r 从 lp 出发往后走 k 步
            # 走不满 k 步就说明不够一组，直接结束
            r = lp
            for _ in range(k):
                r = r.next
                if not r:
                    return dummy.next

            # ============ 第 3 步：先存后改 ============
            l = lp.next                # 这一段原来的头，反转后变成新尾
            rn = r.next                # 这一段后面那个，反转后要接回去

            # ============ 第 4 步：反转 l 到 r ============
            reverse(l, r)

            # ============ 第 5 步：接回去（永远是这 2 根线）============
            lp.next = r                # 前一个 → 新头
            l.next = rn                # 新尾 → 后一个

            # ============ 第 6 步：跳到下一组 ============
            # l 现在是这一组的尾巴，正好就是下一组的前一个
            lp = l