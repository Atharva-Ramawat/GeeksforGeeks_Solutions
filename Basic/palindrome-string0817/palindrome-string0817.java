class Solution {
    boolean isPalindrome(String s) {
        // code here
        StringBuilder sb = new StringBuilder(s);
        String reversed = sb.reverse().toString();
        
        if(s.equals(reversed)){
            return true;
        }
        else{
            return false;
        }
    }
}
