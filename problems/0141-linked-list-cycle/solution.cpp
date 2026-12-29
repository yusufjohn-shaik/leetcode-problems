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
    bool hasCycle(ListNode *head) {
        ListNode* a=head;
        for(int i=0;i<10001;i++){
            if(a==NULL){
                return false;
            }
            a=a->next;
        }
        return true;
    }
};
