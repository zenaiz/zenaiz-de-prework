[Home](../README.md) / **Topic 6**

# First look at Databricks

<p><img src="../support/images/topic6.svg" width="100%" alt="Topic 6 of 7. What if there were ten million orders?"></p>

**Allow 2 hours.** You’ll run the same rules in Databricks, the platform you’ll use in the main program.

## Your steps

**The number on a file is the step where you first use it.** Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Open the notebook](#step-1) | [`1_spark_notebook.ipynb`](1_spark_notebook.ipynb) | 35 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Make a Spark table](#step-2) | In the notebook | 15 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Use the same rules in Spark](#step-3) | In the notebook | 25 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **4** | [Try: find the trusted number](#step-4) | In the notebook | 30 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **5** | [Check your answer](#step-5) | In the notebook | 10 min |

**If you get stuck**, open the `if-stuck` folder.

**Already used Databricks notebooks?** Do step 1, then go straight to [Try](#try).

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt=""> Watch: why not use one laptop?

MangoLane has 453 rows this week. Your laptop needs less than a second. A large company may have billions of rows, and one laptop would run out of memory.

<p><img src="../support/images/spark.svg" width="100%" alt="pandas uses one laptop and suits small files. Spark on Databricks shares the work across many computers and suits very large data."></p>

| Word | Meaning |
|---|---|
| **Spark** | A tool that shares one job across many computers |
| **PySpark** | Spark, written in Python |
| **Databricks** | A website where you write and run Spark in your browser |
| **Notebook** | A page made of small cells. You run one cell at a time |

**The rules don’t change. Only the tool changes.**

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt=""> Follow: your first Spark notebook

<a name="step-1"></a>

### Step 1: Open the notebook (35 min)

**Make your free account**

1. Open the [Databricks Free Edition guide](https://docs.databricks.com/aws/en/getting-started/free-edition) and choose the **signup page** link.
2. Sign up with your email. Choose **Free Edition**, not a free trial.
3. Wait for your workspace to open.

> [!WARNING]
> Free Edition is free. If a page asks for a payment card, you are in the wrong place. Close it and use the link above.

**Bring in the notebook**

1. In Databricks, choose **Workspace** on the left.
2. Open the three-dot menu at the top right and choose **Import**.
3. Choose **1_spark_notebook.ipynb** from the **06-databricks** folder on your laptop.
4. Choose **Import**, then open the notebook.

<p><img src="../support/images/import-notebook.svg" width="100%" alt="Databricks. Choose Workspace, open the three-dot menu, choose Import and select the notebook file."></p>

<a name="step-2"></a>

### Step 2: Make a Spark table (15 min)

Click inside the first grey cell. Press **Shift + Enter** to run it and move to the next one. The first run can take a minute while Databricks starts.

Look for **Rows: 62**. It is Monday’s raw file again.

<a name="step-3"></a>

### Step 3: Use the same rules in Spark (25 min)

Run the next cells one by one and compare them with Topic 4.

| Rule | pandas, in Topic 4 | PySpark, here |
|---|---|---|
| Tidy the spelling | `.str.strip().str.lower()` | `F.lower(F.trim(...))` |
| Keep each order once | `drop_duplicates(...)` | `dropDuplicates([...])` |
| Keep some rows | `orders[...]` | `orders.filter(...)` |

Look for **Different orders: 58**. The last cell uses SQL, as in Topic 5. Spark understands both.

**One thing is new.** Spark waits. It does no work until you ask for an answer, with `count()` or `show()`.

> [!NOTE]
> **Good place to stop for today.** Save your files. Next time, continue with step 4.

<a name="try"></a>
<a name="step-4"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt=""> Step 4, Try: find the trusted number

In the notebook, find this line.

```python
trusted = once  # Your turn: add two filters here
```

1. Remove the test orders.
2. Keep only the delivered orders.
3. Run the cell. The number should be one you know well.

<details><summary>Hint 1 • How do I write a filter?</summary>

Start with `once.filter(...)`. The condition uses a column: `F.col("status") == "delivered"`.

</details>
<details><summary>Hint 2 • How do I add two filters?</summary>

Put one after the other: `once.filter(...).filter(...)`.

</details>
<details><summary>Hint 3 • How do I say “not a test”?</summary>

Put `~` in front: `~F.col("order_id").startswith("TEST")`.

</details>

<a name="check"></a>
<a name="step-5"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt=""> Step 5, Check: does Spark agree with you?

Run the last cell. Look for **4 / 4 checks passed**.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained solution](if-stuck/README.md).

**No account, or the site is not opening?** Read the [notebook with answers](if-stuck/notebook_with_answers.ipynb) on GitHub. Tell your mentor, and carry on with Topic 7. You don’t need Databricks for it.

> <img src="../support/images/check.svg" width="24" align="top" alt=""> **Done?** You ran Spark. In the main program you’ll use this same screen every day.

### If something goes wrong

| If you see | What to do |
|---|---|
| `name 'spark' is not defined` | Run this notebook in Databricks, not on your laptop. |
| `name 'orders' is not defined` | Run the cells from the top, in order. |
| It says the compute limit is reached | Free Edition has a daily limit. Come back tomorrow. Your notebook is saved. |
| Import does not accept the file | Choose the file that ends in `.ipynb`, not the folder or the ZIP. |

[Explained solution](if-stuck/README.md) · [Optional practice](6_optional_practice.md)

---

| [← Topic 5: Asking with SQL](../05-sql/README.md) | [Help](../support/README.md) | [Topic 7: One pipeline →](../07-pipeline/README.md) |
|:---|:---:|---:|
