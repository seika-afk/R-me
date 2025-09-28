# r-me: AI-Powered README Generator

`r-me` is a command-line tool designed to simplify the creation of professional GitHub READMEs. It leverages Google's Generative AI (Gemini) to analyze your project files and automatically generate a well-structured `README.md`, offering an interactive way to refine the output.

## Features

*   **AI-Powered Generation:** Utilizes Google Gemini to intelligently generate README content based on provided code files.
*   **Multi-File Analysis:** Processes one or more specified project files to gather context.
*   **Interactive Refinement:** Offers a choice to either generate the README directly or provide additional instructions/alterations to guide the AI.
*   **Markdown Output:** Saves the generated README in standard Markdown format (`README.md`).
*   **CLI Interface:** Easy to use from the command line.

## Installation

1.  **Clone the repository** (if applicable) or download `index.py`.
2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate # On Windows: `venv\Scripts\activate`
    ```
3.  **Install dependencies:**
    ```bash
    pip install pyfiglet InquirerPy google-generativeai python-dotenv
    ```
4.  **Set up Google Gemini API Key:**
    *   Obtain an API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
    *   Create a `.env` file in the same directory as `index.py` and add your API key:
        ```
        GOOGLE_API_KEY="YOUR_API_KEY_HERE"
        ```

## Usage

Run the `index.py` script from your terminal, providing the names of the files you want to include in the README generation as command-line arguments.

```bash
python index.py your_script.py another_module.py docs/notes.md
```

The script will then display a prompt:
```
Alter :
  > continue
  > alter
```
*   Select `> continue` to let the AI generate a README based solely on the provided files.
*   Select `> alter` to input additional instructions or specific focus points for the AI before it generates the README.

After the generation process, a `README.md` file will be created in your current directory.

## Dependencies & Requirements

*   Python 3.x
*   `pyfiglet`
*   `InquirerPy`
*   `google-generativeai`
*   `python-dotenv`
*   A valid Google Gemini API Key.

## Notes

*   The tool searches for specified files recursively within subfolders.
*   Warnings from the `google-generativeai` library are suppressed by default.