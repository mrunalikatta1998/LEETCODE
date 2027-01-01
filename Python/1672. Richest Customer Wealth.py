"""
1672. Richest Customer Wealth (Easy)
Link: https://leetcode.com/problems/richest-customer-wealth/

Problem: accounts[i] lists customer i's money in each bank.
Return the largest total any customer has.

Example:
    Input:  accounts = [[1, 5], [7, 3], [3, 5]]
    Output: 10
"""


# Approach 1 - Brute force: total each customer, store totals in a list, take the max.
# Time:  O(m * n) - every amount added once (m customers, n banks)
# Space: O(m)     - totals list holds one number per customer
class Solution(object):
    def maximumWealth(self, accounts):
        def add_cust(customer):
            res = 0
            for amount in customer:
                res += amount
            return res

        tot = []
        for customer in accounts:
            tot.append(add_cust(customer))
        return max(tot)


# Approach 2 - Optimal: pass each total straight to max(), no list stored.
# Time:  O(m * n) - same; every amount must be added once
# Space: O(1)     - max() keeps only the biggest so far
class Solution(object):
    def maximumWealth(self, accounts):
        def add_cust(customer):
            res = 0
            for amount in customer:
                res += amount
            return res

        return max(add_cust(customer) for customer in accounts)
