# AI Debug Log

**AI Assistant:** ChatGPT

**Prompt:** This code throws an error / doesn't behave as expected.
Can you identify and explain the issue and how to fix it?

## Bug 1 - bug1.py
**AI Diagnosis:** The if statement is missing a colon, causing a SyntaxError.
**Suggested Fix:** Change `if quantity > 0` to `if quantity > 0:`.
**Alternative Fixes Tested:** None.
**Result:** The program runs successfully and prints Total: 60.

## Bug 2 - bug2.js
**AI Diagnosis:** The program subtracts prices instead of adding them.
**Suggested Fix:** Replace `total - prices[i]` with `total + prices[i]`.
**Alternative Fixes Tested:** None.
**Result:** The program prints 60 instead of -60.

## Bug 3 - bug3.py
**AI Diagnosis:** An empty list causes division by zero.
**Suggested Fix:** Check whether count is zero and return None before dividing.
**Alternative Fixes Tested:** None.
**Result:** An empty list returns None without an exception.
A non-empty list [10, 20, 30] returns 20.0.

## Bug 4 - bug4.js
**AI Diagnosis:** The loop accesses an index outside the array.
**Suggested Fix:** Replace `i <= students.length` with `i < students.length`.
**Alternative Fixes Tested:** None.
**Result:** All three students are printed without undefined.

## Bug 5 - bug5.c
**AI Diagnosis:** strcmp returns zero when two strings are equal.
**Suggested Fix:** Replace `strcmp(first, second) == 1` with `strcmp(first, second) == 0`.
**Alternative Fixes Tested:** None.
**Result:** The program correctly prints Strings are equal.
