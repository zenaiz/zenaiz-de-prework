[Home](../README.md) / **Topic 6**

# Pipeline: let it run by itself

<p><img src="../support/images/topic6.svg" width="100%" alt="Topic 6 of 7. A new day. A new file. Just press Run."></p>

**Allow 1 hour.** When you finish, you will have run a pipeline, broken it and fixed it.

## Your steps

Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 10 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Run it](#step-1) | Notebook **8 Pipeline** | 10 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **2** | [Try: three experiments](#step-2) | Notebook **8 Pipeline**, with [`new_orders.csv`](../data/new_orders.csv) | 30 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **3** | [Check: why do the checks matter?](#step-3) | On this page | 10 min |

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt="Watch"> Watch: what is a pipeline?

Nila loved your number. This morning she is back: *“Can I have it **every day**?”*

You could repeat your steps by hand each morning. Or you could build a **pipeline**: a set of steps that always run in the same order, by themselves. Think of mangoes.

<p><img src="../support/images/pipeline.svg" width="100%" alt="Bronze keeps the raw data, like mangoes straight from the farm. Silver cleans it, washed and sorted. Gold serves it, cut and ready to eat. Nila trusts the answer."></p>

**You use pipelines every day without seeing them.** Your bank’s monthly statement, the “Top 10” list on a video app and the traffic colours on a map all come from one.

<a name="follow"></a>

<a name="step-1"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt="Follow"> Step 1, Follow: run it

Open **8 Pipeline** in Databricks and run each cell. It is ready-made, so just watch. Look for the four checks. They should all say **PASS**.

<p><img src="../support/images/db-19-pass.webp" width="100%" alt="The check cell in the pipeline, with four lines that say PASS"></p>

<a name="try"></a>

<a name="step-2"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt="Try"> Step 2, Try: three experiments

**Allow 30 minutes.** The notebook guides you through each one.

| Experiment | What you do | What you discover |
|---|---|---|
| **1. A new day** | Add Tuesday’s file and run it again | One small change, one new answer |
| **2. Run it twice** | Press Run all again | Do the numbers double? |
| **3. Break it** | Switch off one rule | Wrong numbers can be silent |

For experiment 1, upload **new_orders.csv** from the **data** folder, [the same way as before](../02-databricks/README.md#step-2). Your first cell should then look like this:

<p><img src="../support/images/db-21-files.webp" width="820" alt="The first cell with orders and new_orders in the list"></p>

<a name="check"></a>

<a name="step-3"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt="Check"> Step 3, Check: why do the checks matter?

**1. Why do we keep the messy data in Bronze?**

<details><summary>See the answer</summary>

If we find a mistake in our rules, we can always start again from the original.

</details>

**2. In experiment 3 there was no red error. How did you know that something was wrong?**

<details><summary>See the answer</summary>

One check said **FAIL**. Without the checks, Nila would have received a wrong number, and nobody would have noticed.

</details>

### Write in your diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What surprised you about the pipeline?**

> *Example: I broke it, and there was no error message. Only the check caught it.*

> <img src="../support/images/check.svg" width="24" align="top" alt="Check"> **Done?** All four checks say **PASS** again, and you saw 1371 for the new day.

[Optional practice](optional_practice.md)

<a name="wrong"></a>

### If something goes wrong

| If you see | What to do |
|---|---|
| `TABLE_OR_VIEW_NOT_FOUND` for **new_orders** | Upload [new_orders.csv](../data/new_orders.csv) as a table. Keep the name **new_orders**. |
| A check still says **FAIL** | Remove the `#` from experiment 3. Then choose **Run all**. |
| The last line still shows 30 November | Add `"new_orders"` to the list in the first cell. Then choose **Run all**. |

---

| [← Topic 5: PySpark](../05-pyspark/README.md) | [Help](../support/README.md) | [Topic 7: Tell the manager →](../07-finish/README.md) |
|:---|:---:|---:|
