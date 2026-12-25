[Home](../README.md) / **6. Pipeline Teaser**

# Pipeline Teaser

<p><img src="../help/images/topic6.svg" width="100%" alt="Topic 6 of 7. A new day. A new file. Just press Run."></p>

**About 1 hour.** You will finish with: **a pipeline you ran yourself**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [What is a pipeline?](#read) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [A. Run it once](#run) | 15 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [B. A new day arrives](#new) | 20 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Quick questions](#check) | 10 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> What is a pipeline?

Nila loved your number. This morning she is back.

> “Can I have the same number **every day**?”

You could repeat all your steps each morning. Or you could build a **pipeline**: a set of steps that always run in the same order, by themselves.

Data engineers give the three stages funny names. Think of mangoes.

<p><img src="../help/images/pipeline.svg" width="100%" alt="Bronze keeps the raw data, like mangoes straight from the farm. Silver cleans it, washed and sorted. Gold serves it, cut and ready to eat. Nila trusts the answer."></p>

| Stage | At MangoLane |
|---|---|
| **Bronze** | All the orders, exactly as they came |
| **Silver** | Clean orders, after your three rules |
| **Gold** | One line for each day, ready for Nila |

**This topic is only a taste.** The pipeline is ready-made. You’ll build your own in the main program.

<a name="run"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> A. Run it once

1. Import **pipeline_notebook.ipynb** from the **6-pipeline** folder, [the same way as before](../3-databricks/README.md#notebook).
2. Run the cells from top to bottom. Watch the number of rows at each stage.
3. Look at the last number. It should be **1411**.

<a name="new"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> B. A new day arrives

Tuesday’s orders are in a new file.

1. Upload **new_orders.csv** from the **6-pipeline** folder, [the same way as before](../3-databricks/README.md#upload). Keep the table name **new_orders**.
2. In the notebook, change the first line of code to `files = ["orders", "new_orders"]`
3. Choose **Run all** at the top.

**You should see 1371 for Tuesday, 1 December.** You did not write any new rules. The pipeline did the work.

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Quick questions

**1. Why do we keep the messy data in Bronze?**

<details><summary>See the answer</summary>

If we find a mistake in our rules, we can always start again from the original.

</details>

**2. Which stage would Nila look at?**

<details><summary>See the answer</summary>

Gold. It has the answer, and nothing extra.

</details>

**3. What if you press Run two times? Will the numbers double?**

<details><summary>See the answer</summary>

No. Each run replaces the old result. Try it! A good pipeline gives the same answer every time.

</details>

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Open **my-case-diary.md** in your GitHub copy and add one line.

**What surprised you about the pipeline?**

> *Example: I changed one line, and it cleaned a whole new day of orders.*

---

| [← Python for Data](../5-python/README.md) | [Help](../help/README.md) | [Next: Tell the Manager →](../7-finish/README.md) |
|:---|:---:|---:|
