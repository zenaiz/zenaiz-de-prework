[Home](../README.md) / **Topic 7**

# Tell the manager

<p><img src="../support/images/topic7.svg" width="100%" alt="Topic 7 of 7. One chart. One clear answer."></p>

**Allow 1 hour.** When you finish, you will have a report you can show anyone.

## Your steps

Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Make two charts](#step-1) | Notebook **9 Report** | 15 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **2** | [Try: your own chart and summary](#step-2) | Notebook **9 Report** | 20 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **3** | [Try: send your first pull request](#step-3) | This folder, in your copy | 15 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **4** | [Check: are you ready?](#step-4) | On GitHub | 5 min |

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt="Watch"> Watch: how to tell a manager

Nila’s meeting is in 30 minutes. She does not want to see your code.

| Say this | Not this |
|---|---|
| “We delivered 1,411 orders on Monday.” | “I used dropDuplicates and a filter.” |
| “Airport Road is late four times as often.” | “The average of the CASE column was 23.1.” |

**Start with the answer.** Then give the reason. Then say what should happen next.

<a name="follow"></a>

<a name="step-1"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt="Follow"> Step 1, Follow: make two charts

**Allow 15 minutes.** Open **9 Report** in Databricks. Make charts 1 and 2. Give each one a headline.

Your first chart should look like this. **Can you explain the waves and the peak?**

<p><img src="../support/images/db-16-line.webp" width="100%" alt="A line chart of deliveries each day in November, with small waves and one sharp peak on 27 November"></p>

<details><summary>See the explanation</summary>

The waves are weekends, when people order more. The peak is **Mango Friday**, 27 November.

</details>

<a name="try"></a>

<a name="step-2"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt="Try"> Step 2, Try: your own chart and summary

**Allow 20 minutes.** Chart 3 is yours. What else should Nila know? Then write the three-line summary at the end of the notebook.

<details><summary>Stuck on chart 3? See one idea</summary>

```sql
SELECT s.store_name,
       ROUND(100 * AVG(CASE WHEN o.minutes > 15 THEN 1 ELSE 0 END), 1) AS late_percent
FROM silver_orders AS o
JOIN stores AS s ON o.store_id = s.store_id
WHERE o.status = 'delivered'
GROUP BY s.store_name
ORDER BY late_percent DESC
```

| store_name | late_percent |
|---|---|
| Airport Road | 23.3 |
| Old Town | 5.4 |
| Garden Street | 5.2 |
| Green Park | 5.1 |
| River Side | 5 |
| College Road | 4.9 |
| Lake View | 4.9 |
| Tech Street | 4.9 |

*First 8 of 12 rows.*

Any clear chart is a good answer. A manager should understand it in five seconds.

</details>

<a name="step-3"></a>

### Step 3: Send your first pull request (15 min)

In a team, nobody changes the main copy alone. You put your work on a **branch**, a separate line of work. Then you open a **pull request**, which asks a teammate to check it.

1. In Databricks, choose **File**, then **Export…**

<p><img src="../support/images/db-17-file.webp" width="620" alt="The File menu with Export highlighted"></p>

2. Keep **IPython notebook** and choose **Export**.

<p><img src="../support/images/db-18-export.webp" width="560" alt="The Export window with the Export button highlighted"></p>

3. In your GitHub copy, open the **07-finish** folder. Choose **Add file → Upload files** and drag in your notebook.

4. Type the note `Add my report for Nila`.
5. Below the note, choose **Create a new branch for this commit and start a pull request**. Then choose **Propose changes**.
6. In the description, write one sentence: what should Nila know? Choose **Create pull request**.
7. Send the link to your mentor.

**Don’t choose Merge yet.** Your mentor reads it first. Merging adds your report to the main copy.

<a name="check"></a>

<a name="step-4"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt="Check"> Step 4, Check: are you ready?

In your pull request, open **Files changed**. Beside your report, open the three-dot menu and choose **View file**. Does each chart have a headline? Would Nila find the answer in five seconds?

### Write in your diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What did you learn that you did not know before?**

> *Example: A wrong number can look perfectly normal. You have to check.*

> <img src="../support/images/check.svg" width="24" align="top" alt="Check"> **Done?** Your pull request is open, and your diary has seven lines.

[Optional practice](optional_practice.md)

<a name="wrong"></a>

### If something goes wrong

| If you see | What to do |
|---|---|
| `TABLE_OR_VIEW_NOT_FOUND` for **gold_daily** or **silver_orders** | Run **8 Pipeline** first. |
| The report is not in **07-finish** | It waits in your pull request until your mentor merges it. |
| No chart on GitHub | That is normal. The chart is still safe in Databricks. |

<a name="ready"></a>

## You’re ready

<p><img src="../support/images/finish.svg" width="100%" alt="Case solved. You are ready for the program. You kept a GitHub diary, asked questions in SQL, cleaned data with Python and saw a pipeline run."></p>

Before the program begins, a mentor will ask you to:

1. Show one chart.
2. Read one line from your diary.
3. Explain where 1,411 came from.

There are no marks. Just tell the story in your own words.

**In the main program** you’ll work with larger data, write your own PySpark and build your own pipeline from the beginning.

---

| [← Topic 6: Pipeline](../06-pipeline/README.md) | [Help](../support/README.md) | [Home →](../README.md) |
|:---|:---:|---:|
