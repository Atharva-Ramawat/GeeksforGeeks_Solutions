class Solution {
    static void rotateArr(int arr[], int d) {
        int n = arr.length;
        if (n == 0) return;
        
        // 1. Normalize d: if d > n, rotating n times brings us back to the start
        d = d % n;
        
        // 2. Reverse the first part (indices 0 to d-1)
        reverse(arr, 0, d - 1);
        
        // 3. Reverse the second part (indices d to n-1)
        reverse(arr, d, n - 1);
        
        // 4. Reverse the whole array (indices 0 to n-1)
        reverse(arr, 0, n - 1);
    }
    
    // Helper method to swap elements in place
    static void reverse(int arr[], int start, int end) {
        while (start < end) {
            int temp = arr[start];
            arr[start] = arr[end];
            arr[end] = temp;
            start++;
            end--;
        }
    }
}
