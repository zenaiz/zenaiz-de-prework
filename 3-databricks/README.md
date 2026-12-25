[Home](../README.md) / **3. Databricks**

# Databricks

<p><img src="../help/images/topic3.svg" width="100%" alt="Topic 3 of 7. Set up Databricks. Open the case file."></p>

**About 2 hours.** You will finish with: **a list of what looks wrong in the data**

| | In this topic | Time |
|:---:|---|---:|
| <img src="../help/images/read.svg" width="26" align="top" alt=""> | [What is Databricks?](#read) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [A. Make your free account](#account) | 25 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [B. Upload the data](#upload) | 20 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [C. Bring in the notebook](#notebook) | 10 min |
| <img src="../help/images/do.svg" width="26" align="top" alt=""> | [D. Look at the data](#look) | 40 min |
| <img src="../help/images/check.svg" width="26" align="top" alt=""> | [Compare your clues](#check) | 10 min |
| <img src="../help/images/diary.svg" width="26" align="top" alt=""> | [Diary](#diary) | 5 min |

**Prefer to print the setup steps?** Open the [Databricks Setup Guide (PDF)](Databricks-Setup-Guide.pdf).

<a name="read"></a>

## <img src="../help/images/read.svg" width="30" align="top" alt=""> What is Databricks?

Your laptop can open a small file easily. But a large company may have **billions** of rows. One computer is not enough.

<p><img src="../help/images/spark.svg" width="100%" alt="One computer is fine for a small file. Many computers working together are needed for billions of rows."></p>

**Databricks** is a website that gives you those computers. You write a little code in your browser, and Databricks does the work. **There is nothing to install.**

| Word | Meaning |
|---|---|
| **Table** | Data in rows and columns, like an Excel sheet |
| **Notebook** | A page with notes and code together |
| **Cell** | One small box in a notebook. You run one cell at a time. |

<a name="account"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> A. Make your free account

<p><img src="../help/images/db-signup.svg" width="100%" alt="Databricks sign-up. Choose Personal, which is free forever, not Work. Choose Get Free Edition, then sign up with Google or your personal email."></p>

1. Open the [Databricks sign-up page](https://login.databricks.com/?dbx_source=docs&intent=CE_SIGN_UP).
2. Find the box that says **Personal** and **Free forever**. Choose **Get Free Edition**.
3. Choose **Continue with Google**, or type your personal email.
4. If you use email, Databricks sends you a code. Type it in.
5. Wait for your workspace to open. This can take a few minutes.

> [!WARNING]
> **Never enter a payment card.** Free Edition does not need one. If a page asks for a card, you are in the wrong place. Close it and start again from step 1.

**You only need three things on the left:**

<p><img src="../help/images/db-screen.svg" width="100%" alt="The Databricks menu. New: upload a file. Workspace: your notebooks. Catalog: your tables. You can ignore the rest."></p>

> [!NOTE]
> **Good place to stop.** Your account is ready.

<a name="upload"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> B. Upload the data

<p><img src="../help/images/db-upload.svg" width="100%" alt="Create or modify a table. Drop in orders.csv, wait for the preview, keep the table name orders and choose Create."></p>

1. Choose **New → Add or upload data**.
2. Choose **Create or modify a table**.
3. Drag in **orders.csv**. It is in the **3-databricks** folder on your laptop.
4. Wait for the preview. The first time can take a minute.
5. At the top, keep **workspace** and **default**. Keep the table name **orders**.
6. Choose **Create** at the bottom.

**It worked if** you see a table called **orders** with 10 columns.

<a name="notebook"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> C. Bring in the notebook

<p><img src="../help/images/db-import.svg" width="100%" alt="Choose Workspace, open the three-dot menu, choose Import and select the notebook file."></p>

1. Choose **Workspace** on the left.
2. Open the three-dot menu at the top right and choose **Import**.
3. Choose **databricks_notebook.ipynb** from the **3-databricks** folder.
4. Choose **Import**, then open the notebook.

You’ll do these same four steps for each new notebook.

<a name="look"></a>

## <img src="../help/images/do.svg" width="30" align="top" alt=""> D. Look at the data

<p><img src="../help/images/db-run.svg" width="100%" alt="Click inside the cell, press Shift and Enter, and the answer appears below it."></p>

Work through the notebook from top to bottom. It tells you what to do. **As you go, write down three things that look wrong.**

If Databricks asks you to choose a computer, choose **Serverless**.

<a name="check"></a>

## <img src="../help/images/check.svg" width="30" align="top" alt=""> Compare your clues

<details><summary>See the clues</summary>

1. **Five spellings of two words.** `delivered`, `Delivered`, `DELIVERED`, `cancelled` and `Cancelled`.
2. **Test orders.** They cost ₹1 and took 1 minute.
3. **Missing riders.** The order was delivered, but no rider is written.

There is one more problem in the file. You already know it from Kavya’s story. You’ll find it with SQL.

</details>

**Why did we not fix anything yet?**

<details><summary>See the answer</summary>

A good detective looks first. You can’t fix a problem before you understand it.

</details>

<a name="diary"></a>

## <img src="../help/images/diary.svg" width="30" align="top" alt=""> Diary

Open **my-case-diary.md** in your GitHub copy and add one line.

**What is the strangest thing you saw in the data?**

> *Example: I found test orders that cost ₹1. Nobody received them.*

---

| [← GitHub](../2-github/README.md) | [Help](../help/README.md) | [Next: SQL →](../4-sql/README.md) |
|:---|:---:|---:|
