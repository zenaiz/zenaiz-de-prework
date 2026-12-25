[Home](../README.md) / **Topic 1**

# Your workspace

<p><img src="../support/images/topic1.svg" width="100%" alt="Topic 1 of 7. Can you find Kavya’s order?"></p>

**Allow 1 hour.** Finish [the laptop setup](../00-start-here/2_set_up_your_laptop.md) first. At the end, your laptop and your private GitHub page will both show the same change.

## Your steps

**The number on a file is the step where you first use it.** Go in order.

| Step | What you do | File or place | Time |
|:---:|---|---|---:|
| <img src="../support/images/watch.svg" width="26" align="top" alt="Watch"> | [Watch: see the idea](#watch) | On this page | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **1** | [Make your own copy](#step-1) | On GitHub | 10 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **2** | [Invite your mentor](#step-2) | On GitHub | 5 min |
| <img src="../support/images/follow.svg" width="26" align="top" alt="Follow"> **3** | [Bring your copy to your laptop](#step-3) | On GitHub and in VS Code | 10 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **4** | [Try: find Kavya’s order](#step-4) | [`4_try_order.py`](4_try_order.py) | 10 min |
| <img src="../support/images/try.svg" width="26" align="top" alt="Try"> **5** | [Try: save it to GitHub](#step-5) | On GitHub | 15 min |
| <img src="../support/images/check.svg" width="26" align="top" alt="Check"> **6** | [See your change in both places](#step-6) | [`6_check.py`](6_check.py) | 5 min |

**If you get stuck**, open the `if-stuck` folder.

<a name="watch"></a>

## <img src="../support/images/watch.svg" width="30" align="top" alt=""> Watch: where does a saved file go?

<p><img src="../support/images/workspace.svg" width="100%" alt="Save changes the file on your laptop. Choose the file you changed. Upload and commit it, and GitHub keeps that version in your private copy."></p>

| Word | Meaning |
|---|---|
| **Repository** (repo) | A project folder on GitHub that remembers its history |
| **Commit** | One saved version, with a short message from you |
| **Private** | Only you and the people you invite can see it |

You do all of this in your browser. **There are no Git commands to learn.**

<a name="follow"></a>

## <img src="../support/images/follow.svg" width="30" align="top" alt=""> Follow: make your own copy

<a name="step-1"></a>

### Step 1: Make your own copy on GitHub (10 min)

1. [Create a free GitHub account](https://github.com/signup) if you need one, and sign in.
2. Open the master link from your coordinator and bookmark it.
3. Choose **Use this template → Create a new repository**.

<p><img src="../support/images/template.png" width="480" alt="Use this template menu with Create a new repository"></p>

4. Choose your own account as the owner.
5. Name it `zenaiz-de-prework-S01`. Replace S01 with your student number.
6. Select **Private**.
7. Choose **Create repository**.

Can you see the **Private** badge beside the name?

<p><img src="../support/images/private.png" width="820" alt="Private badge beside the repository name on the left and Settings on the right"></p>

> [!WARNING]
> If it says **Public**, stop. Ask your mentor for help before you add any work.

<a name="step-2"></a>

### Step 2: Invite your mentor (5 min)

1. In your copy, open **Settings → Collaborators → Add people**.
2. Enter the exact GitHub username from your coordinator.

<p><img src="../support/images/invite.png" width="560" alt="Add people button under Manage access"></p>

Invite only your mentor. You can continue while the invitation is pending.

<a name="step-3"></a>

### Step 3: Bring your copy to your laptop (10 min)

1. On your repo’s front page, choose **Code → Download ZIP**.
2. Open your **Downloads** folder. Right-click the ZIP file and choose **Extract All**.
3. In VS Code, choose **File → Open Folder**.
4. Pick the folder where you can see **01-workspace** and **02-python** side by side. It may be one level inside.
5. Choose **Terminal → New Terminal**.

**Always open this same folder.** Every command in this course starts there.

<a name="try"></a>
<a name="step-4"></a>

## <img src="../support/images/try.svg" width="30" align="top" alt=""> Step 4, Try: find Kavya’s order

Open [4_try_order.py](4_try_order.py) in VS Code. Run it once.

```sh
python 01-workspace/4_try_order.py
```

It prints `MangoLane | M000 | New`. That is not Kavya’s order.

1. Change the order number to **M101**.
2. Change the status to **Delivered**.
3. Save the file and run it again.

Change only the two values inside quotes. You should see:

```text
MangoLane | M101 | Delivered
```

<details><summary>Hint 1 • The old result still appears</summary>

Press Ctrl+S to save. Then check that you opened the file from the same folder as your terminal.

</details>
<details><summary>Hint 2 • Python complains about a name</summary>

Keep the quotes around each value. Without them, Python thinks the word is a name.

</details>

<a name="step-5"></a>

### Step 5: Save it to GitHub (15 min)

1. On GitHub, open your own copy.
2. Open the folder **01-workspace**.
3. Choose **Add file → Upload files**.
4. Drag **4_try_order.py** from your laptop into the box.
5. Type this message: `Record Kavya's order M101`
6. Choose **Commit changes**.

<p><img src="../support/images/save-to-github.svg" width="100%" alt="Upload files page on GitHub. Drag your saved file into the box, write a short message and choose Commit changes."></p>

GitHub replaces the old file with yours and remembers both versions.

<a name="check"></a>
<a name="step-6"></a>

## <img src="../support/images/check.svg" width="30" align="top" alt=""> Step 6, Check: can you see your change in both places?

**On your laptop**

```sh
python 01-workspace/6_check.py
```

If you see **FIX**, correct the first one and run it again.

**On GitHub**

Open **01-workspace → 4_try_order.py** in your copy. Look for **M101** and **Delivered**.

> [!TIP]
> **Stuck for 15 minutes?** Open the [explained solution](if-stuck/README.md).

> <img src="../support/images/check.svg" width="24" align="top" alt=""> **Done?** Your laptop is ready, and your first change is on GitHub.

### If something goes wrong

| If you see | What to do |
|---|---|
| `python` is not recognized | Go back to [the laptop setup](../00-start-here/2_set_up_your_laptop.md#wrong). |
| `No such file or directory` | Your terminal is in the wrong folder. Open the folder where you can see **01-workspace**, then open a new terminal. |
| No **Use this template** button | Sign in to GitHub and open the master link again. |
| The upload made a second file | You uploaded it to the front page. Open **01-workspace** first, then upload. |

[Explained solution](if-stuck/README.md) · [Optional practice](7_optional_practice.md)

---

| [← Start here: laptop setup](../00-start-here/2_set_up_your_laptop.md) | [Help](../support/README.md) | [Topic 2: How Python counts →](../02-python/README.md) |
|:---|:---:|---:|
