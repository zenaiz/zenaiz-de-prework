[Home](../README.md) / **5. Python for Data**

# Python for Data

<p><img src="../help/images/topic5.svg" width="100%" alt="Topic 5 of 7. Teach Python three simple rules."></p>

**About 3 hours.** You will finish with: **the true number for Nila**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [Why Python?](#read) | 15 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Part 1: Three small ideas](#part1) | 45 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Part 2: Repeat the work](#part2) | 45 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Part 3: Clean 51,202 rows](#part3) | 55 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Quick questions](#check) | 15 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> Why Python?

SQL is great for **asking**. Python is great for **doing**.

With SQL you found the problems. Now you need to fix them, in the same way, every time. You’ll write the rules once in Python, and it will never get tired or skip a row.

**New to Python? That’s fine.** You need only three small ideas to begin.

<p><img src="../help/images/python-ideas.svg" width="100%" alt="Three ideas. A name holds a value. A list holds many values. An if makes a decision."></p>

If you have learned Python before, Part 1 will be quick.

<a name="part1"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> Open the notebook

Import **python_notebook.ipynb** from the **5-python** folder, [the same way as before](../3-databricks/README.md#notebook).

### Part 1: Three small ideas

Names, lists and `if`. Change a value, run the cell and see what happens. You can’t break anything.

> [!NOTE]
> **Good place to stop.** Take a break if you like. Your work is saved.

<a name="part2"></a>

### Part 2: Repeat the work

A loop does the same work for every order. A function is a small machine you can use again.

> [!NOTE]
> **Good place to stop.** Take a break if you like. Your work is saved.

<a name="part3"></a>

### Part 3: Clean 51,202 rows

**PySpark** is Python for big data. You’ll clean the whole table with three rules, and each rule is one line.

| Rule | In plain words | The word to look for |
|---|---|---|
| **1** | Same spelling for everyone | `lower` |
| **2** | Keep each order once | `dropDuplicates` |
| **3** | Remove the test orders | `filter` |

Then comes the moment of truth. **Don’t scroll down here until you have your number.**

<details><summary>I have my number. Show me.</summary>

<p><img src="../help/images/answer.svg" width="100%" alt="1,529 rows on Monday. Take away 29 saved twice, 1,500. Take away 10 test orders, 1,490. Take away 79 cancelled, 1,411."></p>

**1,411 orders.** You can explain every step, so Nila can trust it.

</details>

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Quick questions

**1. Why do we keep cancelled orders in the clean table?**

<details><summary>See the answer</summary>

Because they really happened. We only leave them out when we count deliveries.

</details>

**2. A friend says: “Remove every order with no rider.” Is that a good rule?**

<details><summary>See the answer</summary>

No. Some of those orders were delivered, and only the rider’s name is missing. You would lose real orders.

</details>

**3. What does `dropDuplicates(["order_id"])` do?**

<details><summary>See the answer</summary>

It keeps one row for each order number.

</details>

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Open **my-case-diary.md** in your GitHub copy and add one line.

**What is the true number, and how do you know?**

> *Example: I removed the repeats, the test orders and the cancelled orders. What was left is ...*

---

| [← SQL](../4-sql/README.md) | [Help](../help/README.md) | [Next: Pipeline Teaser →](../6-pipeline/README.md) |
|:---|:---:|---:|
