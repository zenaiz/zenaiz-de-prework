[Home](../README.md) / **Topic 2**

# How Python counts

<p><img src="../support/images/topic2.svg" width="100%" alt="Topic 2 of 7. One order, saved twice. What did we really sell?"></p>

**Allow 2 hours.** Your task is to add up MangoLane’s sales without counting any order twice.

## Your steps

**The number on a file is the step where you first use it.** Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Read one order](#step-1) | [`1_read_one_order.py`](1_read_one_order.py) | 20 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Count the delivered rows](#step-2) | [`2_count_delivered.py`](2_count_delivered.py) | 20 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Spot a repeat](#step-3) | [`3_spot_a_repeat.py`](3_spot_a_repeat.py) | 15 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **4** | [Try: add up the real sales](#step-4) | [`4_try_sales.py`](4_try_sales.py) | 45 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **5** | [Check your total](#step-5) | [`5_check.py`](5_check.py) | 15 min |

**If you get stuck**, open the `if-stuck` folder. The `supplied` folder holds helper files. Don’t change them.

**Already comfortable with loops and functions?** Go straight to [Try](#try).

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt=""> Watch: what did we really sell?

Kavya tapped **Pay** twice, so her order was saved twice. She bought mangoes once. Another customer cancelled.

<p><img src="../support/images/count-once.svg" width="100%" alt="M101 is delivered, so add 240 rupees. The second M101 has been seen before, so skip it. M105 is cancelled, so skip it. Total sales are 240 rupees."></p>

**Two rules give the real total:** count delivered orders, and count each order number once.

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt=""> Follow: three small programs

For each step, open the file, guess the result, then run it.

<a name="step-1"></a>

### Step 1: Read one order (20 min)

Open [1_read_one_order.py](1_read_one_order.py). A **dictionary** holds one order. Each name, such as `"status"`, has a value.

```sh
python 02-python/1_read_one_order.py
```

```text
M101 costs 240
Count this order
```

`==` asks “are these the same?” A single `=` stores a value.

**Predict, then try.** Change `"delivered"` on line 3 to `"cancelled"`, save and run. Which message appears now? Change it back and save.

<a name="step-2"></a>

### Step 2: Count the delivered rows (20 min)

Open [2_count_delivered.py](2_count_delivered.py). The orders come from a **list** in [orders.py](supplied/orders.py).

```sh
python 02-python/2_count_delivered.py
```

```text
Rows: 3
Delivered rows: 2
```

| Word | What it does |
|---|---|
| `def` | Gives a block of code a name, so you can use it again |
| `for` | Picks up one order at a time |
| `if` | Decides whether this order counts |
| `return` | Gives back the answer, after the loop ends |

**But only one order was really delivered.** The other row is Kavya’s repeat.

<a name="step-3"></a>

### Step 3: Spot a repeat (15 min)

Open [3_spot_a_repeat.py](3_spot_a_repeat.py). It keeps a list called `seen`, like a shopkeeper ticking off order numbers.

```sh
python 02-python/3_spot_a_repeat.py
```

```text
M101 new
M101 repeat, skip it
M105 new
Different orders: 2
```

> [!NOTE]
> **Good place to stop for today.** Save your files. Next time, continue with step 4.

<a name="try"></a>
<a name="step-4"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt=""> Step 4, Try: what did we really sell?

Open [4_try_sales.py](4_try_sales.py) and complete **total_sales(orders)**.

1. Skip any order number you have already seen.
2. Add the `amount` only when the order was **delivered**.
3. Return the total.

| Batch | What to add | Expected |
|---|---|---:|
| First | M101 once | 240 |
| Second | M101 once, M102 and M106 | 2105 |

```sh
python 02-python/4_try_sales.py
```

<details><summary>Hint 1 • Where do I start?</summary>

Use the loop from step 2. Make an empty list called `seen` before the loop, as in step 3.

</details>
<details><summary>Hint 2 • How do I skip an order?</summary>

Inside the loop, check `if order["order_id"] in seen:` and write `continue` below it. That moves on to the next order. Otherwise, add the number to `seen`.

</details>
<details><summary>Hint 3 • My total is too small</summary>

Put `return total` after the loop, not inside it. Check the spaces at the start of the line.

</details>

<a name="check"></a>
<a name="step-5"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt=""> Step 5, Check: will it work for tomorrow’s orders?

```sh
python 02-python/5_check.py
```

Look for **6/6 checks passed**. It also tries orders you have not seen.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained solution](if-stuck/README.md).

> <img src="../support/images/check.svg" width="24" align="top" alt=""> **Done?** You can now explain why one order can look like two. In Topic 3 you’ll meet a real file with 62 rows.

### If something goes wrong

| If you see | What to do |
|---|---|
| `IndentationError` | Use four spaces for each level. Lines inside the loop must line up. |
| `KeyError` | Check the spelling: `"order_id"`, `"status"` and `"amount"`. |
| The total is 0 | Compare the status with `"delivered"`, all in small letters. |

[Explained solution](if-stuck/README.md) · [Optional practice](6_optional_practice.md)

---

| [← Topic 1: Your workspace](../01-workspace/README.md) | [Help](../support/README.md) | [Topic 3: Reading raw data →](../03-raw-data/README.md) |
|:---|:---:|---:|
