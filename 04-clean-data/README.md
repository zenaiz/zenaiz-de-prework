[Home](../README.md) / **Topic 4**

# Cleaning data

<p><img src="../support/images/topic4.svg" width="100%" alt="Topic 4 of 7. Which rows should we trust?"></p>

**Allow 2 hours.** You’ll write four rules and find the number that three teams could not agree on.

## Your steps

**The number on a file is the step where you first use it.** Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Fix the spelling](#step-1) | [`1_fix_the_spelling.py`](1_fix_the_spelling.py) | 20 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Remove the repeats](#step-2) | [`2_remove_the_repeats.py`](2_remove_the_repeats.py) | 20 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Set the tests aside](#step-3) | [`3_set_tests_aside.py`](3_set_tests_aside.py) | 20 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **4** | [Try: put the rules together](#step-4) | [`4_try_clean.py`](4_try_clean.py) | 45 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **5** | [Check your rules](#step-5) | [`5_check.py`](5_check.py) | 10 min |

**If you get stuck**, open the `if-stuck` folder. The `supplied` folder holds helper files. Don’t change them.

**Already comfortable with cleaning data in pandas?** Go straight to [Try](#try).

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt=""> Watch: why did three teams give three numbers?

Every team counted honestly. They used different rules.

| Team | What they counted | Answer |
|---|---|---:|
| App | Every row | 62 |
| Stores | Different order numbers | 58 |
| Riders | Rows marked delivered | 54 |

**Clear rules, written down and applied in order,** give one number.

<p><img src="../support/images/four-rules.svg" width="100%" alt="62 raw rows. Tidy the spelling, still 62. Remove 4 repeats, 58. Set 2 tests aside, 56 clean orders. 48 of them were delivered."></p>

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt=""> Follow: one rule at a time

Watch the number of rows before and after each rule. **A rule that loses rows you didn’t expect is a bug.**

<a name="step-1"></a>

### Step 1: Fix the spelling (20 min)

Open [1_fix_the_spelling.py](1_fix_the_spelling.py). The new idea is on the left of the `=`. It puts the tidy text **back** into the column.

```python
orders["status"] = orders["status"].str.strip().str.lower()
```

```sh
python 04-clean-data/1_fix_the_spelling.py
```

Five spellings become two. No rows are lost.

<a name="step-2"></a>

### Step 2: Remove the repeats (20 min)

```sh
python 04-clean-data/2_remove_the_repeats.py
```

```text
Before: 62 rows
After: 58 rows
```

`keep="first"` keeps the earliest row for each order number.

**Predict, then try.** Change `subset="order_id"` to `subset="amount"`, save and run. Why is this a bad rule? Two customers can spend the same amount, and one of them would disappear. Change it back.

<a name="step-3"></a>

### Step 3: Set the tests aside (20 min)

Open [3_set_tests_aside.py](3_set_tests_aside.py). `~` means **not**.

```python
set_aside = orders[is_test]
orders = orders[~is_test]
```

```sh
python 04-clean-data/3_set_tests_aside.py
```

**We set rows aside. We don’t throw them away.** Someone may ask why they are missing. This file still has the repeats, so it says 60.

> [!NOTE]
> **Good place to stop for today.** Save your files. Next time, continue with step 4.

<a name="try"></a>
<a name="step-4"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt=""> Step 4, Try: put the rules together

Open [4_try_clean.py](4_try_clean.py). Write one line of code under each rule in `clean(orders)`.

1. Tidy the spelling of `status`.
2. Keep each `order_id` once.
3. Remove the test orders.
4. Fill an empty `rider_id` with `Not recorded`.

```sh
python 04-clean-data/4_try_clean.py
```

```text
Raw rows: 62
Clean orders: 56
Delivered: 48
```

**48 is the number everyone can trust,** and you can explain every step.

<details><summary>Hint 1 • My change has no effect</summary>

pandas gives back a new table. Store it: `orders = orders.drop_duplicates(...)`.

</details>
<details><summary>Hint 2 • How do I remove tests in one line?</summary>

Put the question inside the brackets: `orders = orders[~orders["order_id"].str.startswith("TEST")].copy()`. The `.copy()` makes a fresh table for the next rule.

</details>
<details><summary>Hint 3 • How do I fill the empty riders?</summary>

Use `.fillna("Not recorded")` on the column, and store it back in `orders["rider_id"]`.

</details>

<a name="check"></a>
<a name="step-5"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt=""> Step 5, Check: can we trust your rules?

```sh
python 04-clean-data/5_check.py
```

Look for **6/6 checks passed**. It also makes sure the raw table did not change.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained solution](if-stuck/README.md).

> <img src="../support/images/check.svg" width="24" align="top" alt=""> **Done?** You turned 62, 58 and 54 into one number, 48. In Topic 5 the manager has more questions.

### If something goes wrong

| If you see | What to do |
|---|---|
| `Clean orders: 58` | Rule 3 is missing or has no `~`. |
| `Clean orders: 48` | You removed cancelled orders too. They are real orders, so keep them. |
| `SyntaxError` | Count the brackets. Each `(` and `[` needs a partner. |

[Explained solution](if-stuck/README.md) · [Optional practice](6_optional_practice.md)

---

| [← Topic 3: Reading raw data](../03-raw-data/README.md) | [Help](../support/README.md) | [Topic 5: Asking with SQL →](../05-sql/README.md) |
|:---|:---:|---:|
