# PDF Manager CLI 📝

Advanced PDF management tool with merge, split, and rotate capabilities.

---

## Features

* Merge multiple PDFs into one file
* Split PDF by page range
* Rotate PDF pages by a specified angle
* CLI interface with logging and error handling

---

## Installation

```bash
git clone  https://github.com/mudassirejaz-art/Pdf_Manager_Cli.git
cd pdf_manager_cli
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Usage

### Merge PDFs

```bash
python src/pdf_manager.py --merge 'file1.pdf' 'file2.pdf' -o merged.pdf
```

### Split PDF

```bash
python src/pdf_manager.py --split 'file.pdf' --pages 1-5 -o split.pdf
```

### Rotate PDF

```bash
python src/pdf_manager.py --rotate 'file.pdf' --angle 90 -o rotated.pdf
```

---

## Notes

* Use quotes around file names if they contain spaces.
* Output files will be saved in the current working directory.

---

## License

MIT
