[Home](../README.md) / **Topic 2**

# Databricks: open the case file

<p><img src="../support/images/topic2.svg" width="100%" alt="Topic 2 of 7. Set up Databricks. Open the case file."></p>

**Allow 2 hours.** When you finish, your workspace will be ready and you will have three clues.

## Your steps

Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 10 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Make your free account](#step-1) | In your browser | 15 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Upload the data](#step-2) | [`data`](../data/README.md) folder, from your ZIP | 25 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Import the notebooks](#step-3) | [`notebooks`](../notebooks/README.md) folder, from your ZIP | 10 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **4** | [Try: take the tour](#step-4) | Notebook **1 Databricks tour** | 50 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **5** | [Check: compare your clues](#step-5) | On this page | 10 min |

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt="Watch"> Watch: what is Databricks?

Your laptop can open a small file easily. But Excel stops at about one million rows, and large companies have **billions**. One computer is not enough.

<p><img src="../support/images/spark.svg" width="100%" alt="One computer is fine for a small file. Many computers working together are needed for billions of rows."></p>

**Databricks** is a website that gives you those computers. You write a little code in your browser, and Databricks does the work. **There is nothing to install.**

| Word | Meaning |
|---|---|
| **Table** | Data in rows and columns |
| **Notebook** | A page with notes and code together |
| **Cell** | One small box in a notebook. You run one cell at a time. |
| **Serverless** | The computer that Databricks gives you |

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt="Follow"> Follow: set up your workspace

<a name="step-1"></a>

### Step 1: Make your free account (15 min)

1. Open the [Databricks sign-up page](https://login.databricks.com/?dbx_source=docs&intent=CE_SIGN_UP).

2. Find **Personal, Free forever**. Choose **Get Free Edition**.

<p><img src="../support/images/db-1-choose.webp" width="760" alt="Databricks sign-up with two boxes. The Personal box, marked Free forever, and its Get Free Edition button are highlighted"></p>

3. Choose **Continue with Google**, or type your personal email and use the code it sends you.

<p><img src="../support/images/db-2-signup.webp" width="420" alt="Sign up for Free Edition with Continue with Google and the email box highlighted"></p>

> [!WARNING]
> **Never enter a payment card.** Free Edition does not need one. If a page asks for a card, you chose the wrong box. Close it and start again.

4. Wait for the **Welcome to Databricks** page. There are many buttons, but you need only three.

<p><img src="../support/images/db-3-home.webp" width="100%" alt="The Databricks home page with New, Workspace and Catalog highlighted"></p>

| | Button | You use it to |
|:---:|---|---|
| **1** | **New** | Upload a data file |
| **2** | **Workspace** | Open your notebooks |
| **3** | **Catalog** | See your tables |

> [!NOTE]
> **Small windows may pop up**, such as “What’s new” or “Try it”. Close them. You don’t need them.

> [!NOTE]
> **Good place to stop for today.** Your account is ready.

<a name="step-2"></a>

### Step 2: Upload the data (25 min)

You’ll upload three files, one at a time. They are in the **data** folder that you downloaded.

1. Choose **New**, then **Add or upload data**.

<p><img src="../support/images/db-4-new.webp" width="820" alt="The New menu with Add or upload data highlighted"></p>

2. Choose **Create or modify table**.

<p><img src="../support/images/db-5-add.webp" width="820" alt="The Add data page with Create or modify table highlighted"></p>

3. Drag **orders.csv** into the box, or choose **browse**.

<p><img src="../support/images/db-6-drop.webp" width="820" alt="The page where you drop the file"></p>

4. Wait for the preview. The first time can take a minute. Then check three things:

- Catalog is **workspace** and Schema is **default**.
- Table name is **orders**.
- You can see rows and columns below.

Choose **Create table**.

<p><img src="../support/images/db-7-preview.webp" width="100%" alt="The preview of orders.csv with catalog, schema, table name and the Create table button highlighted"></p>

5. Do the same for **stores.csv** and **customers.csv**.

**It worked if** you see three tables on the left.

<p><img src="../support/images/db-8-tables.webp" width="820" alt="The Catalog with three tables: customers, orders and stores"></p>

<a name="step-3"></a>

### Step 3: Import the notebooks (10 min)

You do this **once**. It brings in all nine notebooks.

1. Choose **Workspace** on the left. Open the three-dot menu at the top right and choose **Import**.

<p><img src="../support/images/db-9-import.webp" width="100%" alt="The Workspace page with the three-dot menu and Import highlighted"></p>

2. Drag in **mangolane_notebooks.zip** from the **notebooks** folder. Do not unzip it. Choose **Import**.

<p><img src="../support/images/db-10-zip.webp" width="560" alt="The Import window with the ZIP file and the Import button highlighted"></p>

3. Open the new folder **mangolane_notebooks**. Your nine notebooks are there, in order.

<p><img src="../support/images/db-11-notebooks.webp" width="620" alt="The folder with nine numbered notebooks"></p>

> [!NOTE]
> **Good place to stop for today.** Your workspace is ready. Next time, continue with step 4.

<a name="try"></a>

<a name="step-4"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt="Try"> Step 4, Try: take the tour

**Allow 50 minutes.** Open **1 Databricks tour**. To run a cell, click inside it and press **Shift + Enter**. The answer appears below it.

<p><img src="../support/images/db-12-run.webp" width="100%" alt="A cell with its run button and its answer highlighted"></p>

In this notebook you’ll run code, break it, fix it, and draw your first chart. When it asks you to make a chart, use these two pictures.

1. Choose **+** beside Table, then **Visualization**.

<p><img src="../support/images/db-14-plus.webp" width="720" alt="The plus button beside Table, with Visualization highlighted"></p>

2. Change the type from Scatter to **Bar**. Choose **Save**.

<p><img src="../support/images/db-15-bar.webp" width="100%" alt="The Visualization Editor with Bar chosen and Save highlighted"></p>

**Write down three things that look wrong in the data.**

<a name="check"></a>

<a name="step-5"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt="Check"> Step 5, Check: compare your clues

<details><summary>See the clues</summary>

1. **Five spellings of two words:** `delivered`, `Delivered`, `DELIVERED`, `cancelled` and `Cancelled`.
2. **Orders for ₹1.** They are test orders.
3. **Missing riders.** The order was delivered, but no rider is written.

There is one more problem in the file. You already know it from Kavya’s story.

</details>

**Why did we not fix anything yet?**

<details><summary>See the answer</summary>

A good detective looks first. You can’t fix a problem before you understand it.

</details>

### Write in your diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What is the strangest thing you saw in the data?**

> *Example: I found test orders that cost ₹1. Nobody received them.*

> <img src="../support/images/check.svg" width="24" align="top" alt="Check"> **Done?** You see three tables and nine notebooks in Databricks, and you found the clues.

[Optional practice](optional_practice.md)

<a name="wrong"></a>

### If something goes wrong

| If you see | What to do |
|---|---|
| A page asks for a payment card | You are in the wrong place. Close it. Open the [sign-up steps](#step-1) and choose **Personal**. |
| The first cell takes a long time | Wait a few minutes. Databricks is starting a computer for you. |
| It asks you to choose compute | Choose **Serverless**. |
| Compute is not available today | Free Edition has a daily limit. Come back tomorrow. Your work is safe. |
| The import fails | Choose **mangolane_notebooks.zip**, from the **notebooks** folder. Don’t choose the big ZIP that you downloaded from GitHub. |
| **Run all** stops in the tour notebook | One cell there has a mistake on purpose. Fix it first. |
| The site does not open at college | Try another network, or ask your coordinator. |

---

| [← Topic 1: GitHub](../01-github/README.md) | [Help](../support/README.md) | [Topic 3: SQL →](../03-sql/README.md) |
|:---|:---:|---:|
