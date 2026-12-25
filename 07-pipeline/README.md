[Home](../README.md) / **Topic 7**

# One pipeline

<p><img src="../support/images/topic7.svg" width="100%" alt="Topic 7 of 7. Can one command answer every morning?"></p>

**Allow 2 hours 30 minutes.** Everyone completes this topic. You’ll run a whole pipeline, from raw files to a dashboard, and add one new number to it.

## Your steps

**The number on a file is the step where you first use it.** Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Bronze: keep the raw files](#step-1) | [`1_bronze.py`](1_bronze.py) | 15 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Silver: clean the week](#step-2) | [`2_silver.py`](2_silver.py) | 20 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Gold: make the summary](#step-3) | [`3_gold.py`](3_gold.py) | 25 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **4** | [Open the dashboard](#step-4) | [`4_dashboard.py`](4_dashboard.py) | 15 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **5** | [Run it all with one command](#step-5) | [`5_run_pipeline.py`](5_run_pipeline.py) | 20 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **6** | [Try: add the late orders](#step-6) | [`3_gold.py`](3_gold.py) | 35 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **7** | [Check your new number](#step-7) | [`7_check.py`](7_check.py) | 10 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **8** | [Save your work to GitHub](#step-8) | On GitHub | 5 min |

**If you get stuck**, open the `if-stuck` folder. The `supplied` folder holds helper files. Don’t change them.

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt=""> Watch: how does a file become an answer?

Nila will ask the same question tomorrow, and every day after that. Nobody should clean files by hand each morning.

<p><img src="../support/images/pipeline.svg" width="100%" alt="Bronze keeps the raw files. Silver applies four rules. Gold holds the totals. The dashboard shows the manager’s answer, 48 on Monday."></p>

A **pipeline** is a set of steps that always run in the same order. **Bronze, Silver and Gold** are the names data teams use for the stages. You’ll use them in the main program too.

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt=""> Follow: from raw files to a dashboard

<a name="step-1"></a>

### Step 1: Bronze, keep the raw files (15 min)

Open [1_bronze.py](1_bronze.py). It copies MangoLane’s files and changes nothing.

```sh
python 07-pipeline/1_bronze.py
```

A new folder appears: **07-pipeline/output/bronze**. **Why keep a copy?** If a rule is wrong, you can always start again from here.

<a name="step-2"></a>

### Step 2: Silver, clean the week (20 min)

Open [2_silver.py](2_silver.py). Find your four rules from Topic 4. This time they run on seven files.

```sh
python 07-pipeline/2_silver.py
```

```text
Raw rows: 453
Repeats removed: 27
Tests set aside: 10
Clean orders: 416
```

**Do the numbers add up?** 453 − 27 − 10 = 416. Data engineers check this every time.

<a name="step-3"></a>

### Step 3: Gold, make the summary (25 min)

Open [3_gold.py](3_gold.py). It makes one small table: a row for each store on each day.

```sh
python 07-pipeline/3_gold.py
```

```text
Gold rows: 21
Monday's delivered orders: 48
```

Seven days × three stores = 21 rows. `groupby` works like `GROUP BY` in SQL, and `merge` works like `JOIN`.

> [!NOTE]
> **Good place to stop for today.** Save your files. Next time, continue with step 4.

<a name="step-4"></a>

### Step 4: Open the dashboard (15 min)

```sh
python 07-pipeline/4_dashboard.py
```

Your browser opens MangoLane’s dashboard. Find **48**. Then find the numbers from the three teams.

Choose **Saturday**. How many orders were delivered? You should see **66**. Notice the yellow box: **Late orders, not added yet**. That is your job.

<a name="step-5"></a>

### Step 5: Run it all with one command (20 min)

```sh
python 07-pipeline/5_run_pipeline.py
```

All four stages run in order. If one fails, the next one does not start.

**Run it again.** Is Monday still 48? A good pipeline gives the same answer every time you run it on the same files.

> [!NOTE]
> **Good place to stop for today.** Save your files. Next time, continue with step 6.

<a name="try"></a>
<a name="step-6"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt=""> Step 6, Try: add the late orders

MangoLane promises delivery in 15 minutes. Nila wants to know how many orders were late.

Open [3_gold.py](3_gold.py) and find the two `TRY` lines.

1. **TRY 1:** make a column called `late`. It is True when `minutes` is more than 15.
2. **TRY 2:** add `late_orders` to the summary.
3. Save, then run the whole pipeline again.

```sh
python 07-pipeline/5_run_pipeline.py
```

The yellow box should now show **9** late orders on Monday.

<details><summary>Hint 1 • How do I make the late column?</summary>

Compare the column with 15 and store the result: `delivered["late"] = delivered["minutes"] > 15`.

</details>
<details><summary>Hint 2 • How do I count the late orders?</summary>

Copy the `sales` line. Each line says the new name, the column and what to do: `late_orders=("late", "sum"),`. True counts as 1.

</details>
<details><summary>Hint 3 • The dashboard did not change</summary>

Save `3_gold.py`, then run `5_run_pipeline.py` again. Refresh the browser if an old page is open.

</details>

<a name="check"></a>
<a name="step-7"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt=""> Step 7, Check: can Nila trust it?

```sh
python 07-pipeline/7_check.py
```

Look for **6/6 checks passed**.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained solution](if-stuck/README.md).

<details><summary>See the finished dashboard</summary>

<p><img src="../support/images/dashboard.png" width="100%" alt="MangoLane dashboard. Monday’s trusted number is 48, beside 62, 58 and 54 from the three teams. Late orders shows 9."></p>

</details>

<a name="step-8"></a>

### Step 8: Save your work to GitHub (5 min)

1. In your copy on GitHub, open the folder **07-pipeline**.
2. Choose **Add file → Upload files** and drag in **3_gold.py**.
3. Type this message: `Add late orders to the daily summary`
4. Choose **Commit changes**.

You don’t need to upload the **output** folder. Anyone can make it again by running your pipeline.

<a name="ready"></a>

## You’re ready for Day 1

<p><img src="../support/images/finish.svg" width="100%" alt="You built a number people can trust. Raw data kept safe. Rules anyone can read. Checks that prove it. One command to run."></p>

You took seven messy files and turned them into one answer a manager can use. That is the job you’ll do in the program, with larger data and Databricks.

**What happens next?** Before Day 1, a mentor will ask you to:

1. Show your dashboard.
2. Make one tiny change.
3. Explain where one number came from.

### If something goes wrong

| If you see | What to do |
|---|---|
| `Run 1_bronze.py first.` | Run the steps in order, or use `5_run_pipeline.py`. |
| `KeyError: 'late'` | TRY 1 is missing. Make the column before the summary. |
| `SyntaxError` | Each line inside `agg(...)` ends with a comma. |
| The browser does not open | Open the folder **07-pipeline/output** and double-click **dashboard.html**. |

[Explained solution](if-stuck/README.md) · [Optional practice](9_optional_practice.md)

---

| [← Topic 6: First look at Databricks](../06-databricks/README.md) | [Help](../support/README.md) | [Home](../README.md) |
|:---|:---:|---:|
