# Autotyper

A simple Python script that types out the content of your clipboard when you press **Right Ctrl**.

## Prerequisites

- Python 3.x

## Installation

1.  **Clone or download** this repository.
2.  **Set up a Virtual Environment (Optional but Recommended)**:

    It's best practice to run Python projects in a virtual environment to manage dependencies locally.

    *   **Create the virtual environment**:
        ```bash
        python3 -m venv venv
        ```

    *   **Activate the virtual environment**:
        *   On **Linux/macOS**:
            ```bash
            source venv/bin/activate
            ```
        *   On **Windows**:
            ```bash
            .\venv\Scripts\activate
            ```

3.  **Install dependencies** using pip:

    ```bash
    pip install pynput pyperclip
    ```

    *Note: On Linux, you might also need `xclip` or `xsel` for `pyperclip` to work:*
    ```bash
    sudo apt-get install xclip
    ```

## Usage

Run the script using Python:

```bash
python3 autotyper.py
```

### How to use:
1.  Run the script.
2.  Copy any text to your clipboard (Ctrl+C).
3.  Place your cursor where you want the text to be typed.
4.  Press **Right Ctrl**.
5.  The script will simulate typing the text character by character.
