## 01. Multiply Two Strings

The problem can be found at the following link: [Question Link](https://www.geeksforgeeks.org/problems/multiply-two-strings/1)

### Problem Description

**Task:** Given two numbers as strings s1 and s2. Calculate their Product.Note: The numbers can be negative and You are not allowed to use any built-in function or convert the strings to integers. There can be zeros in the begining of the numbers. You don't need to specify '+' sign in the begining of positive numbers.Examples:Input: s1 = "0033", s2 = "2"

#### Examples

##### Example 1

- **Output:**
```text
"0"Explanation: Anything multiplied by 0 is equal to 0.
```

### Time and Auxiliary Space Complexity

- **Expected Time Complexity:** O(n * m)
- **Expected Auxiliary Space Complexity:** O(n + m)

### Accepted Solutions (1)

#### Solution 1 (Java)

- **Submitted:** 2026-09-20 12:37:41
- **Status:** Correct
- **Marks:** 4

```java
import java.math.BigInteger;
class Solution {
    public String multiplyStrings(String s1, String s2) {
        BigInteger a = new BigInteger(s1);
        BigInteger b = new BigInteger(s2);
        return a.multiply(b).toString();
    }
}
```

*Generated on: 12/25/2026, 5:21:44 PM*