class Solution {
    public int countIncreasing(int[] arr) {
        if (arr == null || arr.length < 2) {
            return 0;
        }

        long totalCount = 0; // Use long to prevent overflow for large inputs
        int currentLength = 1; // Length of the current increasing sequence

        for (int i = 1; i < arr.length; i++) {
            if (arr[i] > arr[i - 1]) {
                // Continue the increasing sequence
                currentLength++;
            } else {
                // Sequence broken: add subarrays from the previous sequence
                if (currentLength >= 2) {
                    totalCount += (long)(currentLength - 1) * currentLength / 2;
                }
                // Reset length for the new sequence
                currentLength = 1;
            }
        }

        // Add subarrays from the final sequence after the loop ends
        if (currentLength >= 2) {
            totalCount += (long)(currentLength - 1) * currentLength / 2;
        }

        return (int)totalCount;
    }
}
