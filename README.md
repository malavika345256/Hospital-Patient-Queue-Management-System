# Hospital Patient Queue Management System

## 📌 Project Overview

The Hospital Patient Queue Management System is a Python-based
command-line application designed to manage patients efficiently.

The system manages regular patients using a FIFO queue and emergency
patients using a priority queue.

## 🎯 Objectives

- Manage regular and emergency patients
- Give priority to emergency patients
- Maintain regular patients using FIFO
- Improve hospital patient queue management
- Demonstrate practical use of data structures

## 🚀 Features

- Add regular patient
- Add emergency patient
- Assign emergency priority
- Serve patients
- Display waiting patients
- Priority-based emergency handling
- Simple command-line interface

## 🛠️ Technologies Used

- Python
- Data Structures
- deque
- heapq
- FIFO Queue
- Priority Queue

## 🧠 Data Structures Used

### Regular Queue

The `deque` data structure is used to manage regular patients using
the FIFO (First In, First Out) principle.

### Emergency Priority Queue

The `heapq` module is used to manage emergency patients according
to their priority.

Priority levels:

- 1 = Critical
- 2 = Serious
- 3 = Normal Emergency

## ▶️ How to Run

Install Python and run:

```bash
python main.py
