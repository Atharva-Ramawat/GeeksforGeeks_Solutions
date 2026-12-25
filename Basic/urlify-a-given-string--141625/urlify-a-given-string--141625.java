class Solution {
    static String URLify(String s) {
        // code here
        StringBuilder sb = new StringBuilder();
        
        for(int i=0;i<s.length();i++){
            if(s.charAt(i) != ' '){
                sb.append(s.charAt(i));
            }else if(s.charAt(i) == ' '){
                sb.append("%20");
            }
        }
        String res = sb.toString();
        return res;
    }
}
