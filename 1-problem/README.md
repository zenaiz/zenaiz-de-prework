[Home](../README.md) / **1. The Problem**

# The Problem

<p><img src="../help/images/topic1.svg" width="100%" alt="Topic 1 of 7. Three teams. Three answers. Who is right?"></p>

**About 1 hour.** You will finish with: **your own guess**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/chat.svg" width="26" align="top" alt=""> | [Your first day](#story) | 10 min |
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [How a tap becomes data](#read) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [Be a detective](#do) | 20 min |
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [Meet the data](#data) | 10 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Quick questions](#check) | 5 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Make your guess](#diary) | 5 min |

<a name="story"></a>

## <img src="../help/images/chat.svg" width="30" align="top" alt=""> Your first day

It is Tuesday, 9 am. It is your first day at **MangoLane**, a company that delivers groceries in 15 minutes.

You have just found your chair when Nila, the manager, walks over. She looks worried.

> “How many orders did we deliver yesterday?
>
> The app team says **1,529**. The stores team says **1,500**. The riders team says **1,450**.
>
> I have a big meeting tomorrow. Can you find out who is right?”

<p><img src="../help/images/story.svg" width="100%" alt="The story in four pictures. Kavya orders mangoes and taps Pay twice. Her order M150000 is saved twice among 51,202 rows. Nila asks for one number and gets 1,529, 1,500 and 1,450. On your first day she asks you to find out who is right."></p>

**This is your case.**

| Who | What they do |
|---|---|
| **Nila** | The manager. She needs one number she can trust. |
| **Arun** | Looks after the app |
| **Zoya** | Looks after the stores |
| **Imran** | Looks after the riders |
| **Kavya** | A customer who loves mangoes |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> How a tap becomes data

When Kavya paid for her mangoes, the app wrote one row in a table.

<p><img src="../help/images/tap.svg" width="100%" alt="One tap on Pay becomes one row in a table, with the order number, time, store, amount, minutes and status."></p>

Think of the apps you used today: food, travel, payments, videos. Each one writes rows like this, all day long.

But the rows are messy. Phones freeze. Networks fail. People test things. **A data engineer makes sure that people can trust the data.**

<p><img src="../help/images/engineer.svg" width="100%" alt="The app makes messy data. The data engineer makes it clean and safe. The manager uses it to make a good decision."></p>

**Why it matters:** MangoLane pays riders for each delivery. If it believes the app team’s 1,529, it pays for deliveries that never happened.

<a name="do"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> Be a detective

You don’t need a tool for this. You only need sharp eyes.

Here are eight rows from Monday. **Find four things that look wrong.**

| order_id | time | store | rider | status | minutes | amount |
|---|---|---|---|---|---:|---:|
| M149999 | 7:39 am | Tech Street | Bhanu | delivered | 9 | 420 |
| M150000 | 7:40 am | Lake View | Leela | delivered | 12 | 240 |
| M150000 | 7:40 am | Lake View | Leela | delivered | 12 | 240 |
| M150001 | 7:41 am | Old Town | Rahul | DELIVERED | 11 | 615 |
| M150002 | 7:43 am | Hill Top | | cancelled | | 330 |
| TEST0256 | 7:44 am | Green Park | | delivered | 1 | 1 |
| M150003 | 7:46 am | Lake View | | delivered | 14 | 780 |
| M150004 | 7:47 am | Market Square | Imran | delivered | 8 | 505 |

*This is a small practice sample.*

<details><summary>Need a hint?</summary>

Compare the order numbers. Read the status column slowly. Look for empty places. One order costs only ₹1.

</details>

<details><summary>See the four problems</summary>

1. **M150000 is there twice.** Kavya tapped Pay two times.
2. **`DELIVERED` and `delivered`** mean the same thing, but they are written in two ways.
3. **TEST0256 is not a real order.** Someone was testing the app.
4. **M150003 was delivered, but no rider is written.** The rider’s phone was offline.

M150002 also has no rider, but that is fine. It was cancelled, so nobody delivered it.

</details>

Now count: **how many real orders were delivered in this small table?**

<details><summary>See the answer</summary>

**Five:** M149999, M150000, M150001, M150003 and M150004.

You counted Kavya’s order once. You left out the test and the cancelled order. That is data cleaning, and you did it by eye.

</details>

<a name="data"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> Meet the data

That was 8 rows. Nila’s real file has **51,202**, and it connects to two other tables.

Open the **[data guide](../data/README.md)**. It shows every table and column. Take 10 minutes to look around, then come back.

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Quick questions

**1. Kavya’s order is in the file twice. How many times did a rider come to her door?**

<details><summary>See the answer</summary>

Once. Data is only a record of what happened, and records can be wrong.

</details>

**2. An order has a `store_id` of S03. Where do you find the store’s name?**

<details><summary>See the answer</summary>

In the **stores** table. S03 is Lake View. The `store_id` connects the two tables.

</details>

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Make your guess

Who do you think is right: the app team, the stores team, the riders team, or nobody?

Write your guess on paper. You’ll save it in the next topic.

---

| [← Home](../README.md) | [Help](../help/README.md) | [Next: GitHub →](../2-github/README.md) |
|:---|:---:|---:|
