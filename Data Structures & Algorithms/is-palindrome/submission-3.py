class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = ""
        for st in s:
            if st.isalnum():
                result += st.lower()
        s1 = result[::-1]
        return result==s1
        
