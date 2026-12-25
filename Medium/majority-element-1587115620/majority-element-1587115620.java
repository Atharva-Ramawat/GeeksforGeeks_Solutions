import java.util.Arrays;

class Solution {
    int majorityElement(int arr[]) {
        // Step 1: Sort the array to group identical elements together O(N log N)
        Arrays.sort(arr);
        
        // Step 2: The majority element must be present at the middle index
        int candidate = arr[arr.length / 2];
        int count = 0;
        
        // Step 3: Count how many times the candidate actually appears O(N)
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == candidate) {
                count++;
            }
        }
        
        // Step 4: Verify if it satisfies the majority condition (> n/2)
        if (count > arr.length / 2) {
            return candidate;
        }
        
        return -1;
    }
}
