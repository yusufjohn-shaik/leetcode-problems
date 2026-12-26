class Solution {
public:
    int maxArea(vector<int>& height) {
        int maxcapacity=0;
        int i=0;
        int j=height.size()-1;
        while(i<j)
        {
            int a=min(height[i],height[j]);
            int d=j-i;
            int cap=d*a;
            maxcapacity=max(maxcapacity,cap);
            if(height[i]<height[j])
            {
                i++;
            }
            else
            {
                j--;
            }
        }
        return maxcapacity;
    }
};
