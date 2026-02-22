# Python File I/O Tutorial 📂

This repository contains the source code and practice examples followed during **Corey Schafer's Python File I/O** tutorial. It serves as a reference implementation for handling file operations in Python efficiently using Context Managers.

## 📚 Topics Covered

### 1. File Access Modes
*   **Reading (`r`):** Iterating through files line-by-line and chunks.
*   **Writing (`w`):** Creating new files and overwriting existing data.
*   **Appending (`a`):** Adding data to logs without data loss.
*   **Read/Write (`r+`):** Advanced handling (seeking and writing).

### 2. Context Managers
*   Implemented the `with` statement to ensure automatic file closure and resource management.
*   Comparison between manual `f.open()` / `f.close()` vs Context Managers.

### 3. Binary Files
*   **Copying Images:** Reading and writing in binary mode (`rb`, `wb`) to copy non-text files (JPEGs, PNGs) chunk by chunk.

## 💻 Code Structure
The code demonstrates:
- How to avoid memory leaks.
- How to copy large files using buffer sizes (chunks) instead of loading the whole file into RAM.
- Navigating file positions using `.seek()` and `.tell()`.

## 🔗 Resources
*   **Course:** [Corey Schafer - Python Tutorial: File Objects](https://www.youtube.com/watch?v=Uh2ebFW8OYM)

---

## 👤 Author

**Rupak Bhowmick**
*   Aspiring QA Automation Engineer & Web3 Enthusiast
*   [View My GitHub Profile](https://github.com/rupak8084)
