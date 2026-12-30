/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */
class Solution {
public:
    ListNode *getIntersectionNode(ListNode *headA, ListNode *headB) {
        ListNode* res = nullptr;
        ListNode* tempa = headA;
        ListNode* tempb = headB;
        while (tempa != nullptr || tempb != nullptr) 
        {
            if (tempa == tempb) 
            {
                res = tempa;
                break;
            }
            if (tempa == nullptr) 
            {
                tempa = headB;
            } 
            else 
            {
                tempa = tempa->next;
            }

            if (tempb == nullptr) 
            {
                tempb = headA;
            } 
            else 
            {
                tempb = tempb->next;
            }
        }
        if (res != nullptr) 
        {
            return res;
        }
        return nullptr;
    }
};
