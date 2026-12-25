[Home](../README.md) / **6. Pipeline Teaser**

# Pipeline Teaser

<p><img src="../help/images/topic6.svg" width="100%" alt="Topic 6 of 7. A new day. A new file. Just press Run."></p>

**About 1 hour.** You will finish with: **a pipeline you ran, broke and fixed**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [What is a pipeline?](#read) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [A. Run it](#run) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [B. Three experiments](#new) | 30 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Quick questions](#check) | 5 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> What is a pipeline?

Nila loved your number. This morning she is back: *“Can I have it **every day**?”*

You could repeat your steps by hand each morning. Or you could build a **pipeline**: a set of steps that always run in the same order, by themselves. Think of mangoes.

<p><img src="../help/images/pipeline.svg" width="100%" alt="Bronze keeps the raw data, like mangoes straight from the farm. Silver cleans it, washed and sorted. Gold serves it, cut and ready to eat. Nila trusts the answer."></p>

**You use pipelines every day without seeing them.** Your bank’s monthly statement, the “Top 10” list on a video app and the traffic colours on a map all come from one.

<a name="run"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> A. Run it

Open **8 Pipeline** in Databricks and run each cell. It is ready-made, so just watch. Look for the four checks. They should all say **PASS**.

<p><img src="../help/images/db-19-pass.webp" width="100%" alt="The check cell in the pipeline, with four lines that say PASS"></p>

<a name="new"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> B. Three experiments

The notebook guides you through each one.

| Experiment | What you do | What you discover |
|---|---|---|
| **1. A new day** | Add Tuesday’s file and run it again | One small change, one new answer |
| **2. Run it twice** | Press Run all again | Do the numbers double? |
| **3. Break it** | Switch off one rule | Wrong numbers can be silent |

For experiment 1, upload **new_orders.csv** from the **data** folder, [the same way as before](../3-databricks/README.md#upload). Your first cell should then look like this:

<p><img src="../help/images/db-21-files.webp" width="820" alt="The first cell with orders and new_orders in the list"></p>

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Quick questions

**1. Why do we keep the messy data in Bronze?**

<details><summary>See the answer</summary>

If we find a mistake in our rules, we can always start again from the original.

</details>

**2. In experiment 3 there was no red error. How did you know that something was wrong?**

<details><summary>See the answer</summary>

One check said **FAIL**. Without the checks, Nila would have received a wrong number, and nobody would have noticed.

</details>

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What surprised you about the pipeline?**

> *Example: I broke it, and there was no error message. Only the check caught it.*

---

| [← Python for Data](../5-python/README.md) | [Help](../help/README.md) | [Next: Tell the Manager →](../7-finish/README.md) |
|:---|:---:|---:|
