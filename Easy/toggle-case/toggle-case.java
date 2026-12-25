class Solution {
    public String toggleCase(String s) {
        // code here
        StringBuilder result = new StringBuilder();
        for(int i = 0;i<s.length();i++){
            char c = s.charAt(i);
            
            if(Character.isLowerCase(c)){
                result.append(Character.toUpperCase(c));
            }
            else{
                result.append(Character.toLowerCase(c));
            }
        }
        return result.toString();
    }
}
