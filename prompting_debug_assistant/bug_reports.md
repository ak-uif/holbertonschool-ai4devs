# Structured Bug Reports

## Bug Report - bug1.py

- **Summary:** The Python program fails with a SyntaxError.
- **Root Cause:** A colon is missing after the if statement.
- **Resolution:** Added a colon after `if quantity > 0`.
- **AI Suggestion:** Correct the Python if statement syntax.
- **Manual Edits:** None beyond the AI suggestion.
- **Lesson Learned:** Always check Python syntax and required punctuation.

## Bug Report - bug2.js

- **Summary:** The program returns -60 instead of 60.
- **Root Cause:** The subtraction operator is used instead of addition.
- **Resolution:** Changed `total - prices[i]` to `total + prices[i]`.
- **AI Suggestion:** Replace subtraction with addition.
- **Manual Edits:** None beyond the AI suggestion.
- **Lesson Learned:** Verify arithmetic operators and compare actual results with expected results.

## Bug Report - bug3.py

- **Summary:** The program crashes when calculating the average of an empty list.
- **Root Cause:** The function attempts to divide by zero.
- **Resolution:** Added a condition that returns None when the list is empty.
- **AI Suggestion:** Check the number of elements before division.
- **Manual Edits:** None beyond the AI suggestion.
- **Lesson Learned:** Always handle edge cases and validate input before performing calculations.

## Bug Report - bug4.js

- **Summary:** The program prints an extra undefined value.
- **Root Cause:** The loop condition uses <= instead of <.
- **Resolution:** Changed the condition to `i < students.length`.
- **AI Suggestion:** Correct the loop boundary.
- **Manual Edits:** None beyond the AI suggestion.
- **Lesson Learned:** Array indexing starts at zero. Always check loop boundaries.

## Bug Report - bug5.c

- **Summary:** Two identical strings are incorrectly reported as different.
- **Root Cause:** The return value of strcmp is misunderstood.
- **Resolution:** Changed `strcmp(first, second) == 1` to `strcmp(first, second) == 0`.
- **AI Suggestion:** Compare the result of strcmp with zero.
- **Manual Edits:** None beyond the AI suggestion.
- **Lesson Learned:** Understand library function return values before using them.

## Conclusion

AI assistance helped identify syntax, logical, runtime,
off-by-one, and library misuse errors. Testing and reviewing
the suggested fixes are essential parts of debugging.
