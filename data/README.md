[Home](../README.md) / **Data**

# The data

One month of orders from MangoLane, a grocery company with 12 stores. **All the data files are in this folder.**

| File | What it holds | Rows | You use it in |
|---|---|---:|---|
| [orders.csv](orders.csv) | Every order in November 2026 | 51,202 | Topics 2 to 7 |
| [stores.csv](stores.csv) | The 12 stores | 12 | Topics 2 to 7 |
| [customers.csv](customers.csv) | The customers | 7,999 | Topics 2 to 7 |
| [new_orders.csv](new_orders.csv) | Orders for 1 December, a new day | 1,470 | Topic 6 only |

You’ll upload these files to Databricks in [Topic 2](../02-databricks/README.md#step-2). GitHub can’t preview **orders.csv** because it is large. That is normal.

## How the tables connect

<p><img src="../support/images/tables.svg" width="100%" alt="Three tables. Customers connects to orders by customer_id. Stores connects to orders by store_id."></p>

One customer can have many orders. One store can have many orders. Each order belongs to one customer and one store.

## orders

| Column | What it means | Example |
|---|---|---|
| `order_id` | The order number | M150000 |
| `order_date` | The day of the order | 2026-11-30 |
| `order_time` | The time of the order. Databricks shows it as 07:40:00 | 7:40 am |
| `order_hour` | Only the hour, from 7 to 22 | 7 |
| `customer_id` | Who ordered. Connects to **customers** | C2048 |
| `store_id` | Which store packed it. Connects to **stores** | S03 |
| `category` | Fruits, Vegetables, Dairy, Snacks, Drinks or Household | Fruits |
| `payment` | UPI, Card, Cash or Wallet | UPI |
| `rider` | Who delivered it. Sometimes empty | Leela |
| `status` | Delivered or cancelled | delivered |
| `minutes` | Minutes from order to door. Empty if cancelled | 12 |
| `amount` | The price in rupees | 240 |

## stores

| Column | What it means | Example |
|---|---|---|
| `store_id` | The store number | S03 |
| `store_name` | The name | Lake View |
| `zone` | The part of the city | South |
| `opened_year` | When it opened | 2021 |

## customers

| Column | What it means | Example |
|---|---|---|
| `customer_id` | The customer number | C2048 |
| `customer_name` | First name and one letter | Kavya R |
| `area` | Where they live | Lake View |
| `plan` | **Plus** members pay monthly and get free delivery. Others are **Basic** | Plus |
| `joined_on` | The day they joined | 2025-03-14 |

## Is it clean?

**No, and that is the point.** Like real company data, it has mistakes in it. You’ll find them, count them and fix them.

It also has a few surprises: a day when everything was slow, a day when everyone wanted fruit, and one store that needs help. Can you find all three?

---

The data is simulated for learning. It does not describe any real person or company.
