[Home](../README.md) / **3. Databricks**

# Databricks

<p><img src="../help/images/topic3.svg" width="100%" alt="Topic 3 of 7. Set up Databricks. Open the case file."></p>

**About 2 hours.** You will finish with: **your workspace ready, and three clues**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [What is Databricks?](#read) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [A. Make your free account](#account) | 15 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [B. Upload the data](#upload) | 25 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [C. Import the notebooks](#import) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [D. Take the tour](#tour) | 50 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Compare your clues](#check) | 5 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> What is Databricks?

Your laptop can open a small file easily. But Excel stops at about one million rows, and large companies have **billions**. One computer is not enough.

<p><img src="../help/images/spark.svg" width="100%" alt="One computer is fine for a small file. Many computers working together are needed for billions of rows."></p>

**Databricks** is a website that gives you those computers. You write a little code in your browser, and Databricks does the work. **There is nothing to install.**

| Word | Meaning |
|---|---|
| **Table** | Data in rows and columns |
| **Notebook** | A page with notes and code together |
| **Cell** | One small box in a notebook. You run one cell at a time. |
| **Serverless** | The computer that Databricks gives you |

<a name="account"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> A. Make your free account

**1.** Open the [Databricks sign-up page](https://login.databricks.com/?dbx_source=docs&intent=CE_SIGN_UP).

**2.** Find **Personal, Free forever**. Choose **Get Free Edition**.

<p><img src="../help/images/db-1-choose.webp" width="760" alt="Databricks sign-up with two boxes. The Personal box, marked Free forever, and its Get Free Edition button are highlighted"></p>

**3.** Choose **Continue with Google**, or type your personal email and use the code it sends you.

<p><img src="../help/images/db-2-signup.webp" width="420" alt="Sign up for Free Edition with Continue with Google and the email box highlighted"></p>

> [!WARNING]
> **Never enter a payment card.** Free Edition does not need one. If a page asks for a card, you chose the wrong box. Close it and start again.

**4.** Wait for the **Welcome to Databricks** page. There are many buttons, but you need only three.

<p><img src="../help/images/db-3-home.webp" width="100%" alt="The Databricks home page with New, Workspace and Catalog highlighted"></p>

| | Button | You use it to |
|:---:|---|---|
| **1** | **New** | Upload a data file |
| **2** | **Workspace** | Open your notebooks |
| **3** | **Catalog** | See your tables |

> [!NOTE]
> **Small windows may pop up**, such as “What’s new” or “Try it”. Close them. You don’t need them.
>
> **Good place to stop.** Your account is ready.

<a name="upload"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> B. Upload the data

You’ll upload three files, one at a time. They are in the **data** folder that you downloaded.

**1.** Choose **New**, then **Add or upload data**.

<p><img src="../help/images/db-4-new.webp" width="820" alt="The New menu with Add or upload data highlighted"></p>

**2.** Choose **Create or modify table**.

<p><img src="../help/images/db-5-add.webp" width="820" alt="The Add data page with Create or modify table highlighted"></p>

**3.** Drag **orders.csv** into the box, or choose **browse**.

<p><img src="../help/images/db-6-drop.webp" width="820" alt="The page where you drop the file"></p>

**4.** Wait for the preview. The first time can take a minute. Then check three things:

- Catalog is **workspace** and Schema is **default**.
- Table name is **orders**.
- You can see rows and columns below.

Choose **Create table**.

<p><img src="../help/images/db-7-preview.webp" width="100%" alt="The preview of orders.csv with catalog, schema, table name and the Create table button highlighted"></p>

**5.** Do the same for **stores.csv** and **customers.csv**.

**It worked if** you see three tables on the left.

<p><img src="../help/images/db-8-tables.webp" width="820" alt="The Catalog with three tables: customers, orders and stores"></p>

<a name="import"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> C. Import the notebooks

You do this **once**. It brings in all nine notebooks.

**1.** Choose **Workspace** on the left. Open the three-dot menu at the top right and choose **Import**.

<p><img src="../help/images/db-9-import.webp" width="100%" alt="The Workspace page with the three-dot menu and Import highlighted"></p>

**2.** Drag in **mangolane_notebooks.zip** from the **notebooks** folder. Do not unzip it. Choose **Import**.

<p><img src="../help/images/db-10-zip.webp" width="560" alt="The Import window with the ZIP file and the Import button highlighted"></p>

**3.** Open the new folder **mangolane_notebooks**. Your nine notebooks are there, in order.

<p><img src="../help/images/db-11-notebooks.webp" width="620" alt="The folder with nine numbered notebooks"></p>

<a name="tour"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> D. Take the tour

Open **1 Databricks tour**. To run a cell, click inside it and press **Shift + Enter**. The answer appears below it.

<p><img src="../help/images/db-12-run.webp" width="100%" alt="A cell with its run button and its answer highlighted"></p>

In this notebook you’ll run code, break it, fix it, and draw your first chart. When it asks you to make a chart, use these two pictures.

**1.** Choose **+** beside Table, then **Visualization**.

<p><img src="../help/images/db-14-plus.webp" width="720" alt="The plus button beside Table, with Visualization highlighted"></p>

**2.** Change the type from Scatter to **Bar**. Choose **Save**.

<p><img src="../help/images/db-15-bar.webp" width="100%" alt="The Visualization Editor with Bar chosen and Save highlighted"></p>

**Write down three things that look wrong in the data.**

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Compare your clues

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

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Add one line to **my-case-diary.md** in your GitHub copy.

**What is the strangest thing you saw in the data?**

> *Example: I found test orders that cost ₹1. Nobody received them.*

---

| [← GitHub](../2-github/README.md) | [Help](../help/README.md) | [Next: SQL →](../4-sql/README.md) |
|:---|:---:|---:|
