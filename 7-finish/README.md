[Home](../README.md) / **7. Tell the Manager**

# Tell the Manager

<p><img src="../help/images/topic7.svg" width="100%" alt="Topic 7 of 7. One chart. One clear answer."></p>

**About 1 hour.** You will finish with: **a report you can show anyone**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [How to tell a manager](#read) | 5 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [A. Make your report](#report) | 40 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [B. Save it to GitHub](#save) | 10 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Last diary line](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> How to tell a manager

Nila’s meeting is in 30 minutes. She does not want to see your code.

| Say this | Not this |
|---|---|
| “We delivered 1,411 orders on Monday.” | “I used dropDuplicates and a filter.” |
| “Airport Road is late four times as often.” | “The average of the CASE column was 23.1.” |

**Start with the answer.** Then give the reason. Then say what should happen next.

<a name="report"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> A. Make your report

Open **9 Report** in Databricks. You’ll make three charts, give each one a headline, and write a three-line summary.

Your first chart should look like this. **Can you explain the waves and the peak?**

<p><img src="../help/images/db-16-line.webp" width="100%" alt="A line chart of deliveries each day in November, with small waves and one sharp peak on 27 November"></p>

<details><summary>See the explanation</summary>

The waves are weekends, when people order more. The peak is **Mango Friday**, 27 November.

</details>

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

<a name="save"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> B. Save it to GitHub

**1.** In Databricks, choose **File**, then **Export…**

<p><img src="../help/images/db-17-file.webp" width="620" alt="The File menu with Export highlighted"></p>

**2.** Keep **IPython notebook** and choose **Export**.

<p><img src="../help/images/db-18-export.webp" width="560" alt="The Export window with the Export button highlighted"></p>

**3.** In your GitHub copy, open the **7-finish** folder. Choose **Add file → Upload files** and drag in your notebook.

**4.** Type the note `Add my report for Nila`. Choose **Commit changes**.

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Last diary line

Add one line to **my-case-diary.md** in your GitHub copy.

**What did you learn that you did not know before?**

> *Example: A wrong number can look perfectly normal. You have to check.*

<a name="ready"></a>

## You’re ready

<p><img src="../help/images/finish.svg" width="100%" alt="Case solved. You are ready for the program. You kept a GitHub diary, asked questions in SQL, cleaned data with Python and saw a pipeline run."></p>

Before the program begins, a mentor will ask you to:

1. Show one chart.
2. Read one line from your diary.
3. Explain where 1,411 came from.

There are no marks. Just tell the story in your own words.

**In the main program** you’ll work with larger data, write your own PySpark and build your own pipeline from the beginning.

---

| [← Pipeline Teaser](../6-pipeline/README.md) | [Help](../help/README.md) | [Home](../README.md) |
|:---|:---:|---:|
