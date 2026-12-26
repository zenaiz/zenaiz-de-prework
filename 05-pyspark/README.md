[Home](../README.md) / **Topic 5**

# PySpark: solve the case

<p><img src="../support/images/topic5.svg" width="100%" alt="Topic 5 of 7. 51,202 rows. Find the one true number."></p>

**Allow 1.25 hours.** When you finish, you will have the true number for Nila.

## Your steps

Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **1** | [Solve the case](#step-1) | Notebook **7 Python 3 PySpark** | 65 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **2** | [Check: can you prove it?](#step-2) | On this page | 5 min |

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt="Watch"> Watch: many computers, one table

Your machine cleaned 8 orders. Nila’s file has **51,202**.

**PySpark** is Python for big data. It gives the work to many computers at the same time. The code you write for 51,202 rows would also work for 5 billion.

| Your rule | In your loop | In PySpark |
|---|---|---|
| One spelling | `order["status"].lower()` | `F.lower("status")` |
| Each order once | `if order_id in seen` | `.dropDuplicates(["order_id"])` |
| No test orders | `order_id.startswith("TEST")` | `.filter("order_id NOT LIKE 'TEST%'")` |

The rules are the same. Only the words are new.

<a name="follow"></a>

<a name="try"></a>

<a name="step-1"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt="Follow"> Step 1, Follow and Try: solve the case

**Allow 65 minutes.** Open **7 Python 3 PySpark** in Databricks.

1. **Follow** the examples. You’ll choose rows, add a column and count groups.
2. Clean the data with your three rules. Watch the number of rows after each one.
3. **Try** the moment of truth. Write the last filter yourself.
4. Do the three practice tasks. The last one is a challenge.

**Your mission:** find the true number for Monday.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained answers](if-stuck/README.md).

<a name="check"></a>

<a name="step-2"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt="Check"> Step 2, Check: can you prove it?

The notebook prints **CASE SOLVED!** when your number is right. Now make sure you can explain it.

<details><summary>I have solved the case. Show me the full picture.</summary>

<p><img src="../support/images/answer.svg" width="100%" alt="1,529 rows on Monday. Take away 29 saved twice, 1,500. Take away 10 test orders, 1,490. Take away 79 cancelled, 1,411."></p>

**Nobody was right.** But every team was right about one part.

</details>

**Why is one table of 51,202 rows easy for one computer, but not 5 billion?**

<details><summary>See the answer</summary>

Five billion rows do not fit on one computer. PySpark cuts the table into parts, and each computer cleans its own part.

</details>

### Write in your diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What is the true number, and how do you know?**

> *Example: I removed the repeats, the test orders and the cancelled orders. What was left is ...*

> <img src="../support/images/check.svg" width="24" align="top" alt="Check"> **Done?** You found the number, and you can explain each step to it.

[Optional practice](optional_practice.md)

<a name="wrong"></a>

### If something goes wrong

| If you see | What to do |
|---|---|
| My number is not 1411 | Check the date and the status in your filter. Then run the notebook again from the top. |
| `NameError: name 'clean' is not defined` | You skipped a cell. Run the notebook again from the top. |
| `UNRESOLVED_COLUMN` | A column name is spelled differently. Compare it with the [data guide](../data/README.md). |

---

| [← Topic 4: Python](../04-python/README.md) | [Help](../support/README.md) | [Topic 6: Pipeline →](../06-pipeline/README.md) |
|:---|:---:|---:|
