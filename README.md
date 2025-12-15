# Simple CLI To-Do Manager

A small command-line to-do list app written in Python.  
Tasks are stored in a text file (`tasks.txt`), so they stay saved between runs.

## Features

- Show all tasks
- Add a new task
- Mark a task as done
- Show a specific task by its number
- Delete a task
- Save tasks to `tasks.txt` after changes and load them on start

## How it works

- Each task is a Python dictionary with:
  - `info`: short title of the task
  - `description`: more details
  - `done`: whether the task is completed (`True` / `False`)
- All tasks are kept in a list in memory while the program is running.
- On exit or after changes, the list is written to `tasks.txt` as plain text.

The file format is:

info,description,done

Each line = one task, values separated by commas.

## REQUIREMENTS

Python 3.x installed

## How to run

1. Put these files in one folder:

filter.py
tasks.py

2. In the terminal, go to that folder:

cd /path/to/your/folder

3. Run the program:

python3 filter.py