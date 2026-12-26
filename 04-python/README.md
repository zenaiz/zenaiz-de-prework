[Home](../README.md) / **Topic 4**

# Python: teach it three rules

<p><img src="../support/images/topic4.svg" width="100%" alt="Topic 4 of 7. Teach Python three simple rules."></p>

**Allow 1.75 hours.** When you finish, your own small machine will clean eight orders and answer 5.

## Your steps

Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 10 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **1** | [Learn the basics](#step-1) | Notebook **5 Python 1 Basics** | 45 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **2** | [Build a cleaning machine](#step-2) | Notebook **6 Python 2 Loops** | 45 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **3** | [Check: do your rules make sense?](#step-3) | On this page | 5 min |

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt="Watch"> Watch: why not only SQL?

SQL is great for **asking**. Python is great for **building**. Data engineers use both, every day.

| When you want to… | Use |
|---|---|
| Ask a quick question | SQL |
| Do many steps, one after another | Python |
| Check your own work, automatically | Python |
| Run the same job every night | Python |

**Three things to remember when you read Python:**

1. Python runs from top to bottom. If you skip a cell, the next one may not work.
2. Spaces at the start of a line have a meaning. They show what is inside an `if` or a loop.
3. An error is not a failure. It is Python telling you where to look.

<a name="follow"></a>

<a name="try"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt="Follow"> Follow and Try: two notebooks

Open each notebook in Databricks. All of them work the same way:

- **Follow** the worked examples. Do each small **Try it** change.
- **Try** the practice tasks and the mission. You write these yourself.
- **Check** your result with the lines that say *You should see*, or with the [answers](if-stuck/README.md).

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained answers](if-stuck/README.md).

**Already know Python?** Do only the practice tasks and the missions.

<a name="step-1"></a>

### Step 1: Learn the basics (45 min)

Open **5 Python 1 Basics**. You’ll use names, text, lists, dictionaries and `if`.

**Your mission:** work out a delivery fee.

> [!NOTE]
> **Good place to stop for today.** Databricks saves your work by itself.

<a name="step-2"></a>

### Step 2: Build a cleaning machine (45 min)

Open **6 Python 2 Loops**. You’ll use loops and functions. The eight orders from your first day are back.

**Your mission:** write one function that counts only the real deliveries. The last cell tries it on tomorrow’s orders too.

<a name="check"></a>

<a name="step-3"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt="Check"> Step 3, Check: do your rules make sense?

**1. Why do we keep cancelled orders in the clean table?**

<details><summary>See the answer</summary>

Because they really happened. We only leave them out when we count deliveries.

</details>

**2. A friend says: “Remove every order with no rider.” Is that a good rule?**

<details><summary>See the answer</summary>

No. Some of those orders were delivered, and only the rider’s name is missing. You would lose real orders.

</details>

### Write in your diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What are your three cleaning rules?**

> *Example: Count each order once. Skip the tests. Read every spelling of delivered.*

> <img src="../support/images/check.svg" width="24" align="top" alt="Check"> **Done?** Your function prints `Real deliveries: 5`, and the last cell says **PASS** three times.

[Optional practice](optional_practice.md)

<a name="wrong"></a>

### If something goes wrong

| If you see | What to do |
|---|---|
| `NameError` | You skipped a cell. Run the notebook again from the top. |
| `IndentationError` | Lines inside `if`, `for` and `def` start with four spaces. |
| `SyntaxError` | Look for a missing bracket, quote or colon `:`. |
| `KeyError` | The name inside `[" "]` is spelled differently. |

---

| [← Topic 3: SQL](../03-sql/README.md) | [Help](../support/README.md) | [Topic 5: PySpark →](../05-pyspark/README.md) |
|:---|:---:|---:|
