# ⏳ Python Console Timer

A simple and professional command-line countdown timer built with Python. It features a HH:MM:SS format, a dynamic visual progress bar, and an audio alert.

## 🚀 Features
- **Precise Formatting:** Displays time in a clear `HH:MM:SS` format using f-string padding.
- **Visual Progress Bar:** A dynamic loading bar (`███---`) that visually shrinks as the time counts down.
- **In-Place Updates:** Uses the carriage return (`\r`) technique to update the same line in the terminal without creating a mess.
- **Audio Alert:** Triggers a system beep sound via `winsound` when the countdown finishes.
- **Clean Code:** Documented with comments explaining each core logic block.

## ⚠️ Requirements
- **OS:** Windows (This project uses the `winsound` library, which is native to Windows).
- **Python Version:** 3.6 or higher.

## 💻 How to Run
1. Make sure you have Python installed on your system.
2. Download or clone the project files.
3. Open your terminal (Command Prompt, PowerShell, or VS Code Terminal) in the project folder.
4. Run the following command:
   ```bash
   python timer.py