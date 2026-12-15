class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cs=set()
        l=0
        ans=0
        for h in range(len(s)):
            while s[h] in cs:
                cs.remove(s[l])
                l+=1
            cs.add(s[h])
            ans=max(ans,h-l+1)
        return ans