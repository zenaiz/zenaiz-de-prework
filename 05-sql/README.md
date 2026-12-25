[Home](../README.md) / **Topic 5**

# Asking with SQL

<p><img src="../support/images/topic5.svg" width="100%" alt="Topic 5 of 7. What does the manager ask next?"></p>

**Allow 2 hours.** You’ll use SQL to answer four questions from Nila, MangoLane’s manager.

## Your steps

**The number on a file is the step where you first use it.** Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Choose rows](#step-1) | [`1_choose_rows.sql`](1_choose_rows.sql) | 20 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Count groups](#step-2) | [`2_count_groups.sql`](2_count_groups.sql) | 20 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Join two tables](#step-3) | [`3_join_tables.sql`](3_join_tables.sql) | 25 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **4** | [Try: answer Nila’s four questions](#step-4) | [`4_try_questions.sql`](4_try_questions.sql) | 40 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **5** | [Check your answers](#step-5) | [`5_check.py`](5_check.py) | 10 min |

**If you get stuck**, open the `if-stuck` folder. The `supplied` folder holds helper files. Don’t change them.

**Already comfortable with GROUP BY and JOIN?** Go straight to [Try](#try).

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt=""> Watch: how do tables work together?

The clean orders are now a table for the **whole week**. It stores `S1`, not the store’s name. Names live in another table.

<p><img src="../support/images/join.svg" width="100%" alt="Orders M103 and M107 have store S1. The stores table says S1 is Lake View. Joined and grouped, Lake View has 2."></p>

**SQL** is the language for asking questions of tables. Data teams use it every day.

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt=""> Follow: three kinds of question

You write SQL in a `.sql` file and run it with a small supplied tool. There is no database server to install.

<a name="step-1"></a>

### Step 1: Choose rows (20 min)

Open [1_choose_rows.sql](1_choose_rows.sql).

```sh
python tools/run_sql.py 05-sql/1_choose_rows.sql
```

You should see five orders. The first is **M118**, ₹1375.

| Word | What it does |
|---|---|
| `SELECT` | Chooses the columns |
| `FROM` | Names the table |
| `WHERE` | Keeps only the matching rows |
| `ORDER BY` | Sorts. `DESC` means largest first |
| `LIMIT` | Stops after that many rows |

**Predict, then try.** Remove the word `DESC` after `amount`, save and run. Which orders come first now? You should see M156, ₹95. Put it back.

<a name="step-2"></a>

### Step 2: Count groups (20 min)

Open [2_count_groups.sql](2_count_groups.sql). `GROUP BY store_id` puts each store’s orders together. `COUNT(*)` counts each group.

```sh
python tools/run_sql.py 05-sql/2_count_groups.sql
```

S1 has **26**, S3 has **13** and S2 has **9**. Add them up. **It is 48 again.**

**Predict, then try.** Change `'delivered'` to `'cancelled'`, save and run. Which store has the most cancelled orders? You should see S2 with 4. Change it back.

<a name="step-3"></a>

### Step 3: Join two tables (25 min)

Open [3_join_tables.sql](3_join_tables.sql).

```sql
FROM orders AS o
JOIN stores AS s ON s.store_id = o.store_id
```

`AS o` gives the table a short name. `ON` says which columns must match.

```sh
python tools/run_sql.py 05-sql/3_join_tables.sql
```

The counts are the same, but now the names are easy to read.

> [!NOTE]
> **Good place to stop for today.** Save your files. Next time, continue with step 4.

<a name="try"></a>
<a name="step-4"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt=""> Step 4, Try: answer Nila’s four questions

Open [4_try_questions.sql](4_try_questions.sql). Write one query under each question.

1. How many orders were delivered on Monday?
2. Which of Monday’s delivered orders were **late**? Late means more than 15 minutes.
3. How many orders did each store deliver in the whole week?
4. What were the total sales for each day?

```sh
python tools/run_sql.py 05-sql/4_try_questions.sql
```

<details><summary>Hint 1 • How do I find the late orders?</summary>

Add one more condition to `WHERE`: `AND minutes > 15`. Select only `order_id` and sort by it.

</details>
<details><summary>Hint 2 • How is question 3 different from step 3?</summary>

Step 3 is only Monday. Remove the date condition to count the whole week.

</details>
<details><summary>Hint 3 • How do I add up money?</summary>

Use `SUM(amount)` in place of `COUNT(*)`. Group by `order_date` and sort by it. Keep only delivered orders.

</details>

<a name="check"></a>
<a name="step-5"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt=""> Step 5, Check: will your queries work tomorrow?

```sh
python 05-sql/5_check.py
```

Look for **4/4 questions passed**. The checker adds a few new orders and asks again.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained solution](if-stuck/README.md).

> <img src="../support/images/check.svg" width="24" align="top" alt=""> **Done?** You can now answer a manager’s question in a few lines. In Topic 6 you’ll see what happens when the data gets very large.

### If something goes wrong

| If you see | What to do |
|---|---|
| `Referenced column "..." not found` | Text needs single quotes: `'delivered'`. |
| `must appear in the GROUP BY clause` | Every column in `SELECT` must be in `GROUP BY`, or inside `COUNT` or `SUM`. |
| `(no query yet)` | Write your query under the line that starts with `-- Question`, then save. |
| `No module named duckdb` | Run `python -m pip install pandas==3.0.5 duckdb==2.0.1`. |

[Explained solution](if-stuck/README.md) · [Optional practice](6_optional_practice.md)

---

| [← Topic 4: Cleaning data](../04-clean-data/README.md) | [Help](../support/README.md) | [Topic 6: First look at Databricks →](../06-databricks/README.md) |
|:---|:---:|---:|
