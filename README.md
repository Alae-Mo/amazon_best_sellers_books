# 📚 Best Selling Amazon Books Analysis

## Why I Made This

So, I like making little fun projects, but one problem I always face as a reader is **knowing what to read next**. Sometimes I get stuck on this “wall” and end up not reading for months.

I don’t want to waste my time or money on a book I might not enjoy. Sure, learning new things is never a waste, but I’d rather invest in books that give me more value. Usually, I try to find books **people loved**, books that got famous, or books recommended by readers with similar interests. But even then, it’s often **too slow to find what I really want**.

Then I stumbled upon a tutorial on [@Codedex.io](https://github.com/Dusch4593) called *"Analyze Best Selling Amazon Books with Pandas"* by Grace Peters ([@Dusch4593](https://github.com/Dusch4593)). And I thought, “Hey, I’ve learned some Python for data science at school… why not put it to the test and actually **benefit from it** ¯\\_(ツ)_/¯”

> PS: I thought about using Google Colab because we used it at school, but I ended up doing this in VS Code instead.

---

## The Dataset

I used the [Amazon Top 50 Bestselling Books 2009-2019 dataset](https://www.kaggle.com/datasets/sootersaalu/amazon-top-50-bestselling-books-2009-2019?resource=download) from Kaggle, made by **@Sooter Saalu**.

* **Rows:** 550 books (top 50 for each year from 2009–2019)
* **Columns (7):**

  * `Name` – Book title
  * `Author` – Book author
  * `User Rating` – Amazon rating (0.0–5.0)
  * `Reviews` – Number of reviews
  * `Price` – Price as of 2020
  * `Year` – Year(s) it ranked
  * `Genre` – Fiction or Non-fiction
* **Cleaning:** Removed duplicate books by the same author → **351 books left**
* **Missing data:** None

---

## What the Project Does

This project lets you explore the dataset and quickly answer questions like:

* Which books have the **highest ratings**?
* How do **fiction vs non-fiction** books compare?
* Who are the **authors that appear most often**?
* Average rating by genre
* Lists of **best-rated fiction and non-fiction books**

**Some books I might actually read next:**

### Best rated fiction books

* Brown Bear, Brown Bear, What Do You See?
* Cabin Fever (Diary of a Wimpy Kid, Book 6)
* Dear Zoo: A Lift-the-Flap Book
* Diary of a Wimpy Kid: Hard Luck, Book 8
* Diary of a Wimpy Kid: The Last Straw (Book 3)

### Best rated non-fiction books

* 5,000 Awesome Facts (About Everything!) (National Geographic Kids)
* Alexander Hamilton
* Barefoot Contessa Foolproof: Recipes You Can Trust: A Cookbook
* Becoming
* Being Mortal: Medicine and What Matters in the End

---

## How It’s Organized

```
best_sellers_books/
│
├─ bestsellers.csv         # Original dataset
├─ main.py                 # Analysis script
├─ Best_Fiction.csv        # Best-rated fiction books
└─ Best_Non_Fiction.csv    # Best-rated non-fiction books
```

---

## Tech / Notes

* Written in **Python 3** using **pandas**
* Analysis done in **VS Code**
* Duplicates removed to make results more accurate
* Focused on making it **easy to see which books are worth reading**

---

## Next Steps

This project is a small experiment, but it can actually help **decide what to read next** based on ratings, popularity, and genre. I might even use it to choose some of my next reads!


