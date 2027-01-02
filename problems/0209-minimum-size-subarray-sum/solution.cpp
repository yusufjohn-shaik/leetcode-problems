class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int left=0;
        int cursum=0;
        int minlen=INT_MAX;
        int n=nums.size();
        for(int i=0;i<n;i++)
        {
            cursum+=nums[i];
            while(cursum>=target)
            {
                minlen=min(minlen,i-left+1);
                cursum-=nums[left];
                left++;
            }
        }   
        if(minlen==INT_MAX)
        {
            return 0;
        }
        else
        {
            return minlen;
        }
    }
};
