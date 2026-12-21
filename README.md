# student-grade-calculator

A simple Python program to calculate student grades based on marks from three subjects.

## Features
- Takes student name and marks for 3 subjects as input
- Calculates average marks
- Assigns grade based on average:
  - **A**: Average ≥ 80
  - **B**: Average ≥ 60
  - **C**: Average ≥ 40
  - **Fail**: Average < 40

## Usage

Run the calculator:
```bash
python3 main.py
```

Run the test cases:
```bash
python3 -m unittest -v
```

## Example

```
Enter student's name: Hudson
Enter mark for Subject 1: 99
Enter mark for Subject 2: 100
Enter mark for Subject 3: 999

--- Student Result ---
Name: Hudson
Average: 399.33
Grade: A
```