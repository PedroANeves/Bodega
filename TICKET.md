# TICKET: BOD-402 - Implement Discounts and Sales Reporting

**As a** Store Manager
**I want** cashiers to be able to apply discounts to items during a sale
**So that** we can run promotions and track how much money we are giving away in discounts.

## Description
Currently, when a cashier sells an item, it always sells at the full price. We need the ability to apply a percentage discount (e.g., 10%, 20%) at the time of sale. Furthermore, I need a way to see our total sales revenue and the total amount of money "lost" to these discounts.

## Acceptance Criteria
1. The `/sell/` endpoint must accept an optional `discount_percentage` (0 to 100).
2. The system must record the actual sale price and the discount amount applied.
3. A new endpoint `/sales_report/` should be created that returns:
   - `total_revenue`: The actual money collected.
   - `total_discounts_given`: The total monetary value of all discounts applied.
4. The inventory quantity must still decrease correctly.

## Notes
Please get this done ASAP, marketing wants to run a 15% off sale next weekend!

