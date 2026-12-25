class Solution {
    public int maxProfit(int[] prices) {
        // Handle edge cases
        if (prices == null || prices.length < 2) {
            return 0;
        }

        int min_price = Integer.MAX_VALUE;
        int max_profit = 0;
        
        for (int i = 0; i < prices.length; i++) {
            // Update the lowest price seen so far
            if (prices[i] < min_price) {
                min_price = prices[i];
            } 
            // Calculate profit if we sold today, and update max_profit if it's higher
            else if (prices[i] - min_price > max_profit) {
                max_profit = prices[i] - min_price;
            }
        }
        
        return max_profit;
    }
}
