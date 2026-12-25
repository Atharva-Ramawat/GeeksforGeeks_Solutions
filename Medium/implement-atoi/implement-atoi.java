class Solution {
    public int myAtoi(String s) {
        // code here
        StringBuilder sb = new StringBuilder();
        Boolean isneg = false;
        
        
        for(int i =0 ;i < s.length();i++){
            if(s.charAt(i) >= 48 && s.charAt(i) <= 57){
                sb.append(s.charAt(i));
            }
            if(s.charAt(i) == '-' && sb.length() == 0){
                isneg = true;
            }
            if(s.charAt(i) == '-' && sb.length() != 0){
                break;
            }
        }
        long num = Long.parseLong(sb.toString());
        if(num > Integer.MAX_VALUE){
            if(isneg){
                return ((Integer.MAX_VALUE * -1) - 1);
            }
            return Integer.MAX_VALUE;
        }
        int result = (int) num;
        
        if(isneg){
            result = result * -1;
        }
        
        return result;
    }
}
