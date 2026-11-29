# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        #early exit
        if not head or not head.next:
            return head
        # 2 in a pair
        cur = head
        def swap(n1,n2,prev):
            n2.next = n1
            #n.next should be nxt
            prev.next = n2
        #首先 每一次 自己swap好之后 还要知道上一个的last element改成自己的头
        #initialize a dummy node as the previous last one
        #如果head节点可能会变 一定要用dummy
        dummy = ListNode(0,head)
        prev = dummy
        while cur:
            #means cur is the end of the linkedlist
            #no need for further swapping, already reach the end
            if cur.next == None:   
                break
            else:
                #nxt is either None/has element
                nxt = cur.next.next
                #cur,cur.next can't be none
                n1,n2 = cur,cur.next
                swap(n1,n2,prev)
                # n2 n1
                #cur.next 还没变成
                prev = n1
                cur = nxt
        #while不成立 说明cur这时候none
        prev.next = cur
        return dummy.next  
'''q1.why dummy
如果 head 可能会变，就用 dummy。
判断方法：问 2 个问题
1.答案的第一个节点，可能不是原来的 head 吗？（head 被删掉了，或者被换到了后面）
2.我会对第一个节点做"改它前一个的 next"这种操作吗？
'''


        

'''
模版 1 删除：203 → 83        学会 dummy + prev 接线
模版 2 反转：206 → 92 → 24 → 25
你刚才 92 的做法就是反转大模版的核心。模版 2 可以分成三层，每一层都包住上一层：

模版 2：反转大模版
第 1 层：反转整条链表（206）
prev, cur = None, head
while cur:
    nxt = cur.next      # 存
    cur.next = prev     # 转
    prev = cur          # 移
    cur = nxt           # 移
return prev             # prev 是新头
第 2 层：反转中间一段（92）= 找两头 → 剪下来 → 第 1 层 → 接回去
dummy = ListNode(0, head)
# ① 找两头：lp = 这一段的前一个，r = 这一段的最后一个
lp, r = ...                    # 🔧 怎么找：数位置（92）/ 往后数 k 个（24、25）
# ② 先存后改
l, rn = lp.next, r.next
r.next = None                  # 剪断
# ③ 第 1 层原样照抄，对 l 开头的这一段做 206
# ④ 接回去
lp.next = r                    # 前一个 → 新头
l.next = rn                    # 新尾 → 后一个
return dummy.next
第 3 层：一组一组反转（24、25）= 循环做第 2 层
dummy = ListNode(0, head)
lp = dummy
while 后面还够一组:              # 🔧 24：lp.next and lp.next.next；25：往后数够 k 个
    找 r、存 l 和 rn、剪断、反转、接回去   # 第 2 层
    lp = l                      # ⭐ 唯一新增：l 现在是这一组的尾，就是下一组的前一个
return dummy.next

'''