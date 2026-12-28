/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        vector<int> values;
        vector<int> final_values;
        ListNode* ans = new ListNode(0, head);
        ListNode* dummy = head;
        while (dummy != nullptr) {
            values.push_back(dummy->val);
            dummy = dummy->next;
        }
        map<int, int> freq;
        for (int value : values) {
            freq[value]++;
        }
        for (auto const& [value, count] : freq) {
            if (count > 1) {
                final_values.push_back(value);
            }
        }
        for (int val : final_values) {
            dummy = ans;
            while (dummy->next != nullptr) {
                if (dummy->next->val == val) {
                    dummy->next = dummy->next->next;
                }
                else {
                    dummy = dummy->next;
                }
            }
        }
        ListNode* res = ans->next;
        return res;
    }
};
