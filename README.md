# Cash Register Change-Making System

We implemented two algorithms to explore how a cash register should give change to a customer.

---

## Algorithms Implemented

### 1. Greedy Algorithm (`find_coins_greedy`)

The greedy algorithm always selects the largest possible coin denomination first.

#### Characteristics
- Extremely fast
- Minimal memory usage
- Simple implementation
- Not guaranteed to be optimal for all coin systems

#### Time & Space Complexity
- Time Complexity: O(n)
- Space Complexity: O(1)
  - n = number of coin denominations

#### Example
Coins: [50, 25, 10, 5, 2, 1]  
Amount: 113
```python
{50: 2, 10: 1, 2: 1, 1: 1}
````
---
### 2. Dynamic Programming Algorithm (`find_min_coins`)
This algorithm computes the minimum number of coins needed for every amount up to the target.

#### Characteristics
* Always finds the optimal solution
* Works for any coin system
* Slower and more memory-intensive

#### Time & Space Complexity
* Time Complexity: O(amount × n)
* Space Complexity: O(amount)

---

## Performance for Large Amounts

* Greedy algorithm is quicker
* Dynamic programming might be impractical due to memory and time constraints

| Amount | Coins                    | Greedy (ms) | DP (ms) | Greedy finds min |
|-------:|--------------------------|------------:|--------:|:----------------:|
|    113 | [50,25,10,5,2,1]         |       0.009 |   0.054 |        ✅         |
|     12 | [10,6,1]                 |       0.002 |   0.006 |        ❌         |
|  1,000 | [500,100,50,20,10,5,2,1] |       0.001 |   0.535 |        ✅         |
|  5,000 | [500,100,50,20,10,5,2,1] |       0.003 |   3.044 |        ✅         |
| 10,000 | [500,100,50,20,10,5,2,1] |       0.006 |   6.042 |        ✅         |
| 50,000 | [500,100,50,20,10,5,2,1] |       0.006 |  28.154 |        ✅         |

---
## Conclusion

* **Use Greedy Algorithm** for:
  * Real-world cash registers
  * Canonical currencies (USD, EUR)
  * Large sums requiring fast performance

* **Use Dynamic Programming** when:
  * Coin denominations are non-standard
  * Optimality is required
  * Amounts are relatively small
