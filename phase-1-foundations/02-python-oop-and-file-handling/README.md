# Lab 02: Python OOP and File Handling

**Phase:** 1, Foundations

## Goal
Model real things with classes and objects, and make programs remember data by reading from and writing to files.

## Lesson log

| Lesson | Topic | Folder |
|--------|-------|--------|
| 007 | String, List and Dict in Depth | [lesson-007](./lesson-007) |
| 008 | File input/output | [lesson-008](./lesson-008) |
| 009 | JSON, CSV and pathlib | [lesson-009](./lesson-009) |
| 010 | Object Oriented Programming, part 1 | [lesson-010](./lesson-010) |
| 011 | Object Oriented Programming, part 2 | [lesson-011](./lesson-011) |

## Project

| Project | Status | Folder |
|---------|--------|--------|
| P02: Student Management System | Complete | [project-02-student-management-system](project-02-student-management-system/) |

## Key takeaways
- A `with open(...)` block closes the file for you, even if an error happens halfway, so data is never left half-written.
- JSON suits nested data like dicts and lists, while CSV suits flat rows and columns, so pick the format that matches the shape of your data.
- `pathlib` treats paths as objects, which keeps file code readable and working on any operating system.
- A class bundles data (attributes) and behavior (methods) together, so each object manages its own state through `self`.