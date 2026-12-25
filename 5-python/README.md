[Home](../README.md) / **5. Python for Data**

# Python for Data

<p><img src="../help/images/topic5.svg" width="100%" alt="Topic 5 of 7. Teach Python three simple rules."></p>

**About 3 hours.** You will finish with: **the true number for Nila**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [Why not only SQL?](#read) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Notebook 5: The basics](#nb1) | 45 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Notebook 6: Loops and functions](#nb2) | 50 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Notebook 7: Solve the case with PySpark](#nb3) | 65 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Quick questions](#check) | 5 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> Why not only SQL?

SQL is great for **asking**. Python is great for **building**. Data engineers use both, every day.

| When you want to… | Use |
|---|---|
| Ask a quick question | SQL |
| Do many steps, one after another | Python |
| Check your own work, automatically | Python |
| Run the same job every night | Python |

**PySpark** is Python for big data. The code you write for 51,202 rows would also work for 5 billion.

**Three things to remember when you read Python:**

1. Python runs from top to bottom. If you skip a cell, the next one may not work.
2. Spaces at the start of a line have a meaning. They show what is inside an `if` or a loop.
3. An error is not a failure. It is Python telling you where to look.

<a name="notebooks"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> Your three Python notebooks

| Notebook | You learn | Your mission |
|---|---|---|
| <a name="nb1"></a>**5 Python 1 Basics** | Names, text, lists, dictionaries, `if` | Work out a delivery fee |
| <a name="nb2"></a>**6 Python 2 Loops** | Loops and functions | Build a small cleaning machine |
| <a name="nb3"></a>**7 Python 3 PySpark** | Work with whole tables | **Find the true number** |

**Already know Python?** Do only the practice tasks in 5 and 6, then spend your time on 7.

There are 8 practice tasks, plus the missions. The [answers](answers.md) are here when you need them.

<details><summary>I have solved the case. Show me the full picture.</summary>

<p><img src="../help/images/answer.svg" width="100%" alt="1,529 rows on Monday. Take away 29 saved twice, 1,500. Take away 10 test orders, 1,490. Take away 79 cancelled, 1,411."></p>

**Nobody was right.** But every team was right about one part.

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

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What is the true number, and how do you know?**

> *Example: I removed the repeats, the test orders and the cancelled orders. What was left is ...*

---

| [← SQL](../4-sql/README.md) | [Help](../help/README.md) | [Next: Pipeline Teaser →](../6-pipeline/README.md) |
|:---|:---:|---:|
