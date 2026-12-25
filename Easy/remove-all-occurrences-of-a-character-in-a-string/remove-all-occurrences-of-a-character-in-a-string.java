class Solution {
    // Function to remove all occurrences of the character from the string
    public void removeCharacter(StringBuilder s, char c) {
        // code here
        
        
        for(int i =0;i< s.length();i++){
            char a = s.charAt(i);
            if(a == c){
                s.deleteCharAt(i);
                i--;
            }
        }
        
    }
}
