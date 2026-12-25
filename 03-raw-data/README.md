[Home](../README.md) / **Topic 3**

# Reading raw data

<p><img src="../support/images/topic3.svg" width="100%" alt="Topic 3 of 7. What is hiding in Monday’s file?"></p>

**Allow 90 minutes.** You’ll open a real data file and write a short health report about it.

## Your steps

**The number on a file is the step where you first use it.** Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Open the file](#step-1) | [`1_open_the_file.py`](1_open_the_file.py) | 15 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Count the statuses](#step-2) | [`2_count_the_statuses.py`](2_count_the_statuses.py) | 15 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Find the repeats](#step-3) | [`3_find_the_repeats.py`](3_find_the_repeats.py) | 15 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **4** | [Try: write a health report](#step-4) | [`4_try_health_report.py`](4_try_health_report.py) | 30 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **5** | [Check your report](#step-5) | [`5_check.py`](5_check.py) | 10 min |

**If you get stuck**, open the `if-stuck` folder. The `supplied` folder holds helper files. Don’t change them.

**Already comfortable with pandas?** Go straight to [Try](#try).

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt=""> Watch: what can go wrong in a file?

The app saves every order in a **CSV file**: one row for each order, with commas between the values. Nobody has checked it. This is called **raw data**.

<p><img src="../support/images/raw-file.svg" width="100%" alt="Five rows from the raw file. M101 is saved twice. One status is spelled differently. TEST115 is a test, not a real order. M105 has no rider."></p>

**A data engineer looks first and changes nothing.** You can’t fix what you haven’t found.

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt=""> Follow: look before you fix

**pandas** is a Python library for tables. You installed it during setup.

<a name="step-1"></a>

### Step 1: Open the file (15 min)

Open [1_open_the_file.py](1_open_the_file.py). `read_csv` loads the file into a table called `orders`.

```sh
python 03-raw-data/1_open_the_file.py
```

Look for `Rows and columns: (62, 7)`. Then look at the first two rows. **Do you see Kavya’s order twice?**

**Predict, then try.** Change `head(4)` to `head(8)`, save and run. One of the new rows has no rider. Which order is it? You should find M105. Change it back.

<a name="step-2"></a>

### Step 2: Count the statuses (15 min)

```sh
python 03-raw-data/2_count_the_statuses.py
```

The app has **five** ways to write two words. A computer treats `delivered` and `DELIVERED` as different.

| Code | What it does |
|---|---|
| `orders["status"]` | Picks one column |
| `.str.strip()` | Removes spaces at both ends |
| `.str.lower()` | Changes every letter to a small letter |
| `.value_counts()` | Counts each different value |

After tidying: **54** delivered and **8** cancelled.

<a name="step-3"></a>

### Step 3: Find the repeats (15 min)

```sh
python 03-raw-data/3_find_the_repeats.py
```

`duplicated()` says **True** for a row whose order number appeared earlier. Python counts True as 1, so `sum()` gives the number of repeats: **4**.

> [!NOTE]
> **Good place to stop for today.** Save your files. Next time, continue with step 4.

<a name="try"></a>
<a name="step-4"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt=""> Step 4, Try: write a health report

Open [4_try_health_report.py](4_try_health_report.py). Replace the three zeros.

1. **repeats:** rows whose `order_id` came before.
2. **tests:** rows whose `order_id` starts with `TEST`. The app team made these to test the app.
3. **cancelled:** use the tidy `status` on the line above.

```sh
python 03-raw-data/4_try_health_report.py
```

```text
rows = 62
repeats = 4
tests = 2
cancelled = 8
```

<details><summary>Hint 1 • How do I count the repeats?</summary>

Step 3 has the answer. Write `orders["order_id"].duplicated().sum()`.

</details>
<details><summary>Hint 2 • How do I find the tests?</summary>

Text columns have `.str.startswith("TEST")`. It gives True or False for each row. Add `.sum()` to count the Trues.

</details>
<details><summary>Hint 3 • How do I count the cancelled rows?</summary>

Compare the tidy column with a word: `(status == "cancelled").sum()`. Keep the brackets.

</details>

<a name="check"></a>
<a name="step-5"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt=""> Step 5, Check: does it work on another file?

```sh
python 03-raw-data/5_check.py
```

Look for **8/8 checks passed**. The checker also uses a small file you have not seen.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained solution](if-stuck/README.md).

> <img src="../support/images/check.svg" width="24" align="top" alt=""> **Done?** You found four repeats, two tests and five spellings, and you changed nothing. In Topic 4 you’ll write the rules that fix them.

### If something goes wrong

| If you see | What to do |
|---|---|
| `No module named pandas` | Run `python -m pip install pandas==3.0.5 duckdb==2.0.1`. |
| `FileNotFoundError` | Keep the `supplied` folder where it is, beside the numbered files. |
| `SyntaxError` | Each line in the report ends with a comma. |

[Explained solution](if-stuck/README.md) · [Optional practice](6_optional_practice.md)

---

| [← Topic 2: How Python counts](../02-python/README.md) | [Help](../support/README.md) | [Topic 4: Cleaning data →](../04-clean-data/README.md) |
|:---|:---:|---:|
