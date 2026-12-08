class Solution:
    def isPalindrome(self, s: str) -> bool:
        lr=[]
        ll=[]
        l=len(s)
        for i in range(l):
            if  s[i].isalnum():
                lr.append(s[i].lower())
        for i in range(l-1,-1,-1):
            if s[i].isalnum():
                ll.append(s[i].lower())
        
        return ll==lr
            
        