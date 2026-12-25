class Solution {
    public boolean isSubSeq(String s1, String s2) {
        // code here
        StringBuilder sb1=new StringBuilder(s1);
        StringBuilder sb2=new StringBuilder(s2);
        int j=0;
        for(int i=0 ;i<sb1.length();i++){
            boolean matched = false;
            for(;j<sb2.length();j++){
                if(sb1.charAt(i) == sb2.charAt(j)){
                    matched = true;
                    j++;
                    break;
                }
            }
            if (!matched){
                return false;
            }
        }
        return true;
    }
}
