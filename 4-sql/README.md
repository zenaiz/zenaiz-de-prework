[Home](../README.md) / **4. SQL**

# SQL

<p><img src="../help/images/topic4.svg" width="100%" alt="Topic 4 of 7. Don’t read 51,202 rows. Ask them questions."></p>

**About 3 hours.** You will finish with: **the reason why the three teams differ**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [What is SQL?](#read) | 15 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Part 1: Find](#part1) | 45 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Part 2: Count](#part2) | 50 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Part 3: Answer the manager](#part3) | 50 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Quick questions](#check) | 15 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> What is SQL?

You can’t read 51,202 rows. But you can **ask** them something.

**SQL** is the language for asking questions of a table. It is more than 50 years old, and almost every company still uses it. It is also the friendliest language to start with, because it reads like English.

<p><img src="../help/images/sql-words.svg" width="100%" alt="SELECT chooses the columns, FROM names the table and WHERE keeps the rows you want."></p>

Read this one aloud:

```sql
SELECT order_id, amount
FROM orders
WHERE amount > 2000
```

*“Select the order number and the amount, from orders, where the amount is more than 2000.”* You just read SQL.

**The most useful idea is `GROUP BY`.** Think of sorting your clothes into piles, then counting each pile.

<p><img src="../help/images/sql-group.svg" width="100%" alt="GROUP BY makes one pile for each payment type. COUNT counts each pile: UPI 3, Card 2, Cash 1."></p>

<a name="part1"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> Open the notebook

Import **sql_notebook.ipynb** from the **4-sql** folder, [the same way as before](../3-databricks/README.md#notebook). It has three parts, and each one ends with a place to stop.

### Part 1: Find

Choose columns, choose rows, and find Kavya. **Your turn:** find the big orders.

<details><summary>Stuck in step 4? See the answer</summary>

Change `amount > 0` to `amount > 2000`. You should see 5 rows.

</details>

> [!NOTE]
> **Good place to stop.** Take a break if you like. Your work is saved.

<a name="part2"></a>

### Part 2: Count

This is the important part. **You’ll find out how each team counted.** Your turn: count the test orders.

<details><summary>Stuck in step 9? See the answer</summary>

Change `M%` to `TEST%`. The `%` means “anything can come after this”. You should see 10.

</details>

> [!NOTE]
> **Good place to stop.** Take a break if you like. Your work is saved.

<a name="part3"></a>

### Part 3: Answer the manager

Nila has more questions. **Your turn:** write one query yourself.

<details><summary>Stuck in step 13? See the answer</summary>

```sql
SELECT payment, COUNT(*) AS orders
FROM orders
GROUP BY payment
ORDER BY orders DESC
```

UPI 32,030, Card 9,024, Cash 7,094 and Wallet 3,054. Keep the line `%sql` at the top of the cell.

</details>

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Quick questions

**1. The app team said 1,529. What did they count?**

<details><summary>See the answer</summary>

Every row, including repeats, test orders and cancelled orders.

</details>

**2. The stores team said 1,500. What did they forget?**

<details><summary>See the answer</summary>

They counted each order once, which is good. But they also counted 79 cancelled orders and 10 test orders.

</details>

**3. The riders team said 1,450. What did they forget?**

<details><summary>See the answer</summary>

They counted only delivered rows, which is good. But they counted repeats and test orders too.

</details>

**So nobody was right.** Each team fixed one problem and missed the others.

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Open **my-case-diary.md** in your GitHub copy and add one line.

**Why did the three teams give different numbers?**

> *Example: They asked different questions. Nobody removed all the wrong rows.*

---

| [← Databricks](../3-databricks/README.md) | [Help](../help/README.md) | [Next: Python for Data →](../5-python/README.md) |
|:---|:---:|---:|
