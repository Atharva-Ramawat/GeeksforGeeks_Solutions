class Solution {
    public static int countDigits(int n) {
        // Code here
        int count = 0;
        
        while(n >= 1 ){
            n= n/10;
            count++;
        }
        return count;
    }
}
