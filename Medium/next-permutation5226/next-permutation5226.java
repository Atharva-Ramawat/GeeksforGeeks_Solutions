class Solution {
    public void nextPermutation(int[] arr) {
        int n = arr.length;
        
        // Step 1: Find the "dip" from right to left
        int i = n - 2;
        while (i >= 0 && arr[i] >= arr[i + 1]) {
            i--;
        }
        
        // If i >= 0, it means the array is NOT strictly descending (like 3, 2, 1)
        if (i >= 0) {
            // Step 2: Find the smallest upgrade from right to left
            int j = n - 1;
            while (j >= 0 && arr[j] <= arr[i]) {
                j--;
            }
            
            // Step 3: Swap the dip and the upgrade
            swap(arr, i, j);
        }
        
        // Step 4: Minimize the rest of the array by reversing it
        // Note: If i == -1 (no dip found), this reverses the entire array!
        reverse(arr, i + 1, n - 1);
    }
    
    // Helper method to swap two elements
    private void swap(int[] arr, int i, int j) {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }
    
    // Helper method to reverse a portion of the array
    private void reverse(int[] arr, int start, int end) {
        while (start < end) {
            swap(arr, start, end);
            start++;
            end--;
        }
    }
}
