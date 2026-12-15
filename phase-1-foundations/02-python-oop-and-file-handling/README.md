# Week 2: Python OOP and File Handling

**Phase:** 1, Foundations

## Goal
Model real things with classes and objects, and make programs remember data by reading from and writing to files.

## Daily log

| Day | Date | Topic | Folder |
|-----|------|-------|--------|
| 008 | 2026-11-16 | String, List and Dict in Depth | [day-008](./day-008) |
| 009 | 2026-11-17 | File input/output | [day-009](./day-009) |
| 010 | 2026-11-18 | JSON, CSV and pathlib | [day-010](./day-010) |
| 011 | 2026-11-19 | Object Oriented Programming | [day-011](./day-011) |
| 012 | 2026-11-20 | Object Oriented Programming | [day-012](./day-012) |




## Key takeaways
- A `with open(...)` block closes the file for you, even if an error happens halfway, so data is never left half-written.
- JSON suits nested data like dicts and lists, while CSV suits flat rows and columns, so pick the format that matches the shape of your data.
- `pathlib` treats paths as objects, which keeps file code readable and working on any operating system.
- A class bundles data (attributes) and behavior (methods) together, so each object manages its own state through `self`.