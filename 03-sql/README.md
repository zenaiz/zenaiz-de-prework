[Home](../README.md) / **Topic 3**

# SQL: ask the data

<p><img src="../support/images/topic3.svg" width="100%" alt="Topic 3 of 7. Don’t read 51,202 rows. Ask them questions."></p>

**Allow 3 hours.** When you finish, you will know why the three teams differ. There are 12 practice tasks, plus the missions.

## Your steps

Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 10 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **1** | [Find what you need](#step-1) | Notebook **2 SQL 1 Find** | 55 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **2** | [Count and compare](#step-2) | Notebook **3 SQL 2 Count** | 55 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **3** | [Connect the tables](#step-3) | Notebook **4 SQL 3 Join** | 50 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **4** | [Check: can you explain it?](#step-4) | On this page | 10 min |

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt="Watch"> Watch: from a question to SQL

**SQL** is the language for asking questions of a table. It is more than 50 years old, and almost every company still uses it.

The hard part is not the words. It is turning a question into small steps. **Ask yourself five things:**

<p><img src="../support/images/sql-recipe.svg" width="100%" alt="Five questions turn into SQL. Which table is FROM. Which rows is WHERE. Which groups is GROUP BY. What to show is SELECT. Which order is ORDER BY."></p>

For example, Nila asks: *“How many orders did each store get on Monday?”*

| Ask yourself | Answer |
|---|---|
| Which table? | orders |
| Which rows? | only Monday |
| Which groups? | one for each store |
| What to show? | the store and the count |
| Which order? | biggest first |

Now it almost writes itself:

```sql
SELECT store_id, COUNT(*) AS orders
FROM orders
WHERE order_date = '2026-11-30'
GROUP BY store_id
ORDER BY orders DESC
```

You don’t need to remember this. Come back to these five questions whenever you feel stuck.

<a name="follow"></a>

<a name="try"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt="Follow"> Follow and Try: three notebooks

Open each notebook in Databricks. All of them work the same way:

- **Follow** the worked examples. Do each small **Try it** change.
- **Try** the practice tasks and the mission. You write these yourself.
- **Check** each answer with the small cell below it. **PASS** is good. **FIX** tells you what to look at.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained answers](if-stuck/README.md).

<a name="step-1"></a>

### Step 1: Find what you need (55 min)

Open **2 SQL 1 Find**. You’ll choose columns and rows, sort them and search for words.

**Your mission:** did MangoLane charge Kavya twice?

> [!NOTE]
> **Good place to stop for today.** Databricks saves your work by itself.

<a name="step-2"></a>

### Step 2: Count and compare (55 min)

Open **3 SQL 2 Count**. You’ll count, add, group and label.

**Your mission:** how did each team get its number?

> [!NOTE]
> **Good place to stop for today.** Next time, connect the tables.

<a name="step-3"></a>

### Step 3: Connect the tables (50 min)

Open **4 SQL 3 Join**. You’ll connect two tables and find percentages.

**Your mission:** tell Nila three things she did not know.

<a name="check"></a>

<a name="step-4"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt="Check"> Step 4, Check: can you explain it?

**1. What is the difference between `WHERE` and `HAVING`?**

<details><summary>See the answer</summary>

`WHERE` removes rows before grouping. `HAVING` removes groups after counting.

</details>

**2. Airport Road is late 23% of the time. Does the data tell you why?**

<details><summary>See the answer</summary>

No. It tells you what is happening, not why. Someone must go and find out.

</details>

### Write in your diary

Add one line to **my-case-diary.md** in your GitHub copy.

**Why did the three teams give different numbers?**

> *Example: They counted different things. Nobody removed all the wrong rows.*

> <img src="../support/images/check.svg" width="24" align="top" alt="Check"> **Done?** You can say how each team got its number.

[Optional practice](optional_practice.md)

<a name="wrong"></a>

### If something goes wrong

| If you see | What to do |
|---|---|
| `TABLE_OR_VIEW_NOT_FOUND` for **orders**, **stores** or **customers** | [Upload that file](../02-databricks/README.md#step-2) again. Keep **workspace** and **default**, and check the table name. |
| `name 'check' is not defined` | Run the first cell under **Practice**. |
| The check looks at the wrong answer | It checks the last query you ran. Run your query again, then the check. |
| `PARSE_SYNTAX_ERROR` | Look for a missing comma, quote or word near the place it shows. |
| `UNRESOLVED_COLUMN` | A column name is spelled differently, or text has no quotes. Write `'delivered'`. |
| `MISSING_AGGREGATION` | A column after `SELECT` is not in `GROUP BY`. Add it there. |
| `invalid syntax` in a SQL cell | The first line must be `%sql`. |
| No rows appear | Check the date. It must look like `'2026-11-30'`. |

---

| [← Topic 2: Databricks](../02-databricks/README.md) | [Help](../support/README.md) | [Topic 4: Python →](../04-python/README.md) |
|:---|:---:|---:|
