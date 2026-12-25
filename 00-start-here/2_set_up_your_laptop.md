[Home](../README.md) / [Start here](README.md) / **Set up your laptop**

# Set up your laptop

<p><img src="../support/images/setup.svg" width="100%" alt="Step 2 of 2. Get your laptop ready to roll. Two free tools, Python and VS Code. About one hour."></p>

**Allow about 1 hour.** You’ll install two free tools, add two small packages and check that everything works.

**Prefer to print it?** Open the [Student Guide (PDF)](Student-Guide.pdf). It has these same steps.

> [!NOTE]
> **Using a prepared college computer?** Skip the installations. Go straight to [Check your tools](#check).

## Before you start

- A Windows laptop, preferably with 16 GB RAM
- Internet for the downloads
- Permission to install software. If Windows asks “Do you want to allow this app to make changes?”, choose **Yes**.

| Step | What you add | Version | What it does |
|:---:|---|---|---|
| 1 | [VS Code](#vscode) | Latest | Where you read code and run commands |
| 2 | [Python](#python) | **3.13** | Runs your programs |
| 3 | [Two packages](#packages) | In the command | Work with tables and SQL |

The pictures below are simple drawings. Your screens may look a little different.

<a name="vscode"></a>

## 1. VS Code

1. Open the [VS Code download page](https://code.visualstudio.com/download).
2. Under Windows, choose **User Installer** and **x64**.
3. Open the downloaded file and accept the agreement.
4. Keep choosing **Next**. Keep **Add to PATH** ticked.
5. Choose **Install**, then **Finish**.

<p><img src="../support/images/setup-vscode.svg" width="100%" alt="VS Code installer. Keep Add to PATH ticked, then choose Next and Install."></p>

**It worked if** VS Code opens.

<a name="python"></a>

## 2. Python 3.13

> [!WARNING]
> **Do not use the big download button on the Python home page.** It gives you a newer version than this course uses.

1. Open the [Python 3.13 page](https://www.python.org/downloads/release/python-31317/).
2. Scroll down to **Files** and choose **Windows installer (64-bit)**.
3. Open the downloaded file.
4. Tick **Add python.exe to PATH** at the bottom.
5. Choose **Install Now**.
6. Choose **Close** when it finishes.

<p><img src="../support/images/setup-python.svg" width="100%" alt="Python 3.13 installer. First tick Add python.exe to PATH, then choose Install Now."></p>

Python 3.12 also works, if you already have it.

<a name="packages"></a>

## 3. Two packages

A **package** adds a new skill to Python. **pandas** works with tables. **DuckDB** lets you ask questions in SQL.

1. Close VS Code and open it again. New tools appear only after this.
2. Choose **Terminal → New Terminal**. This is where you type commands.
3. Use the arrow beside the terminal **+** and choose **Command Prompt**.
4. Paste this command and press Enter.

```sh
python -m pip install pandas==3.0.5 duckdb==2.0.1
```

Wait until you can type again. Look for **Successfully installed**.

<details><summary>Where is Command Prompt?</summary>

<p><img src="../support/images/terminal.png" width="620" alt="Windows terminal menu with Command Prompt in the list"></p>

</details>

<a name="check"></a>

## Check your tools

Run these two commands, one line at a time.

```sh
python --version
python -c "import pandas, duckdb; print('Ready')"
```

<p><img src="../support/images/setup-check.svg" width="100%" alt="Two checks. Python shows 3.13 or 3.12. The packages check shows Ready."></p>

> <img src="../support/images/check.svg" width="24" align="top" alt=""> **Both checks work?** Your laptop is ready. Take a break, then [start Topic 1](../01-workspace/README.md).

<a name="wrong"></a>

## If something goes wrong

| What you see | What to do |
|---|---|
| `python` opens the Microsoft Store, or is not recognized | Run the Python installer again and choose **Modify** or **Repair**. Make sure **Add python.exe to PATH** or **Add Python to environment variables** is ticked. Reopen VS Code. |
| `python` shows 3.14 or higher | Install Python 3.13 as shown in step 2. Then use `py -3.13` in place of `python` in the course commands. |
| `No module named pandas` | Repeat step 3. If you use `py -3.13`, use it in that command too. |
| `No matching distribution found` | You have a different Python version. Check with `python --version`. |
| The download is blocked or times out | Try another network, such as your phone’s hotspot. |
| Windows will not let you install | Use a prepared college computer, or ask your coordinator. |

Still stuck after 15 minutes? Send your mentor the exact error and the command. More fixes are on the [Help page](../support/README.md).

## You don’t need to install these

**Git, a database and Spark are not needed.** You’ll use GitHub and Databricks in your browser.

<details><summary>Using macOS or Linux?</summary>

Install the same versions. Type `python3` in place of `python` if needed.

</details>
<details><summary>Preparing college computers? Checklist for lab teams</summary>

1. Install VS Code and Python 3.13 for all users, with Python on the system Path.
2. Install the two packages for all users with the command in step 3.
3. Allow access to github.com, pypi.org, files.pythonhosted.org and databricks.com.
4. Sign in as a student and run both checks on this page.

</details>

---

| [← Start here](README.md) | [Help](../support/README.md) | [Topic 1: Your workspace →](../01-workspace/README.md) |
|:---|:---:|---:|
