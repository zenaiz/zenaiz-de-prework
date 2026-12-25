[Home](../README.md) / **4. SQL**

# SQL

<p><img src="../help/images/topic4.svg" width="100%" alt="Topic 4 of 7. Don’t read 51,202 rows. Ask them questions."></p>

**About 3 hours.** You will finish with: **the reason why the three teams differ**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [From a question to SQL](#read) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Notebook 2: Find what you need](#nb1) | 55 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Notebook 3: Count and compare](#nb2) | 55 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Notebook 4: Connect the tables](#nb3) | 50 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Quick questions](#check) | 5 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> From a question to SQL

**SQL** is the language for asking questions of a table. It is more than 50 years old, and almost every company still uses it.

The hard part is not the words. It is turning a question into small steps. **Ask yourself five things:**

<p><img src="../help/images/sql-recipe.svg" width="100%" alt="Five questions turn into SQL. Which table is FROM. Which rows is WHERE. Which groups is GROUP BY. What to show is SELECT. Which order is ORDER BY."></p>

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

<a name="notebooks"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> Your three SQL notebooks

Open them in Databricks. Each one takes about an hour and ends with a mission.

| Notebook | You learn | Your mission |
|---|---|---|
| <a name="nb1"></a>**2 SQL 1 Find** | Choose columns and rows, sort, search | Did MangoLane charge Kavya twice? |
| <a name="nb2"></a>**3 SQL 2 Count** | Count, add, group, label | How did each team get its number? |
| <a name="nb3"></a>**4 SQL 3 Join** | Connect tables, find percentages | Tell Nila three things she did not know |

Every notebook has worked examples, then practice tasks that you write yourself. **There are 12 practice tasks, plus the missions.** Try each one for 10 minutes before you open the [answers](answers.md).

> [!NOTE]
> **Good places to stop:** the end of each notebook. Databricks saves your work by itself.

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Quick questions

**1. What is the difference between `WHERE` and `HAVING`?**

<details><summary>See the answer</summary>

`WHERE` removes rows before grouping. `HAVING` removes groups after counting.

</details>

**2. Airport Road is late 23% of the time. Does the data tell you why?**

<details><summary>See the answer</summary>

No. It tells you what is happening, not why. Someone must go and find out.

</details>

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Add one line to **my-case-diary.md** in your GitHub copy.

**Why did the three teams give different numbers?**

> *Example: They counted different things. Nobody removed all the wrong rows.*

---

| [← Databricks](../3-databricks/README.md) | [Help](../help/README.md) | [Next: Python for Data →](../5-python/README.md) |
|:---|:---:|---:|
