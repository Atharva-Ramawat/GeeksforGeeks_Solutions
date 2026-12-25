class Solution {
    public char nonRepeatingChar(String s) {
        // code here
        StringBuilder sb = new StringBuilder(s);
        for(int i=0;i<sb.length();i++){
            char a = sb.charAt(i);
            boolean matched = false;
            for(int j=0;j<sb.length();j++){
                if(i!=j &&  sb.charAt(i) == sb.charAt(j)){
                    matched = true;
                    j++;
                    break;
                }
            }
            if(matched == false){
                return sb.charAt(i);
            }
        }
        return '$';
    }
}
