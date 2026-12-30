[README.md](https://github.com/user-attachments/files/37003909/README.md)
Sabai Phyu - 6805140053

## About this repo

My class work was split in 2 parts, in two different repos, and it was looking messy.
I asked my teacher and made this new repo, so all the work is in one place and easier to check.
The old repos are still there, so the original work and dates can be seen.

Part 1 - bank account quiz (September 2026)
https://github.com/6805140053-oss/st211-quizzes-6805140053

Part 2 - lab 1 to lab 6 (November 2026)
https://github.com/6805140053-oss/pytest-course-labs

## Where everything is now

| Folder | What is inside | From |
|---|---|---|
| lab01_first_tests | first simple tests | part 2 |
| lab02_test_cases | bank account quiz | part 1 |
| lab02_test_cases | test cases for total, discount and quantity | part 2 |
| lab03_organization | test classes, smoke, skip and xfail | part 2 |
| lab04_fixtures | fixtures and conftest.py | part 2 |
| lab05_parametrize | parametrize tests | part 2 |
| lab06_mocking | mocking the payment and the time | part 2 |

shop.py is the code that the labs are testing. The bank quiz uses bank.py.

## What I changed from the old repos

- renamed the folders and the bank files
- fixed the names of the two old bank tests
- added get_timestamp and checkout to shop.py, lab 6 needs them and they were missing
- withdraw does not accept 0 or negative amounts now, and there are 3 more bank tests

The other lab tests are the same as before.

## How to run

    pip install -r requirements.txt
    pytest

Result should be 53 passed, 1 skipped and 1 xfailed. The skipped and xfailed ones are examples in lab 3.

To run:

    pip install -r requirements.txt
    pytest
