class Solution {
    public static boolean checkPangram(String s) {
        // code here
        if (s.length() < 26){
            return false;
        }
        for(int i = 65, j = 97; i <= 90 && j <= 122; i++, j++){
            boolean matched = false;
            
            for(int r =0;r<s.length();r++){ 
                if((int) s.charAt(r) == i || (int) s.charAt(r) == j){
                    matched = true;
                    break;
                }
            }
            if(!matched){
                return false;
            }
        }
        return true;
    }
}
