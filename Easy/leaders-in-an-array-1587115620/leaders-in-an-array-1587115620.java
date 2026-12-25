import java.util.ArrayList;
import java.util.Collections;

class Solution {
    static ArrayList<Integer> leaders(int arr[]) {
        ArrayList<Integer> ar = new ArrayList<>();
        int n = arr.length;
        
        if (n == 0) return ar;
        
        int maxSoFar = arr[n - 1];
        ar.add(maxSoFar);
        
        for (int i = n - 2; i >= 0; i--) {
            if (arr[i] >= maxSoFar) {
                maxSoFar = arr[i]; 
                ar.add(arr[i]);    
            }
        }
        
       
        Collections.reverse(ar);
        
        return ar;
    }
}
