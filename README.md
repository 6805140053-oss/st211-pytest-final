# ST211 Pytest Labs

Sabai Phyu - 6805140053

My class work was in two repos, so I put it together in this one.

Old repos:
- https://github.com/6805140053-oss/st211-quizzes-6805140053 (bank account)
- https://github.com/6805140053-oss/pytest-course-labs (lab 1 to lab 6)

Changed from the old repos:
- renamed the folders and the bank files
- added get_timestamp and checkout to shop.py, lab 6 needs them and they were missing
- withdraw does not accept 0 or negative amounts now, and there are 3 more bank tests

To run:

    pip install -r requirements.txt
    pytest
