# Developer Guide - AI Audit Assistant

## For Contributors and Developers

This guide provides information for developers who want to contribute to or extend the AI Audit Assistant.

---

## Project Structure

```
ai-audit-assistant/
├── audit_assistant.py      # Core analysis engine
├── gui.py                  # GUI application
├── create_icon.py          # Icon generation utility
├── run.bat                 # Windows launcher
├── setup.bat               # Setup script
├── build.ps1               # Build automation script
├── setup.py                # Python package configuration
├── requirements.txt        # Python dependencies
├── gui.spec                # PyInstaller specification
├── installer.nsi           # NSIS installer script
├── .github/
│   └── workflows/
│       └── build.yml       # GitHub Actions CI/CD
├── README.md               # User documentation
├── INSTALLATION.md         # Installation guide
└── LICENSE.txt             # MIT License
```

---

## Development Environment Setup

### Prerequisites
- Python 3.8 or newer
- Git
- Visual Studio Code (recommended)
- PyInstaller (for building executables)

### Quick Start

1. **Clone the repository**
```bash
git clone https://github.com/shevaughn101/audit_assistant.git
cd audit_assistant
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
pip install -e .
```

4. **Run the application**
```bash
python gui.py
```

---

## Code Architecture

### Core Modules

#### `audit_assistant.py`
Main analysis engine with the following key functions:

- `configure_api(api_key)` - Configure Gemini API
- `read_document(path)` - Read and validate documents
- `ai_audit_tool(document_path, query, api_key)` - Main analysis function

**Design Principles:**
- Error handling for robustness
- Logging for debugging
- Type hints for clarity
- Docstrings for documentation

#### `gui.py`
Tkinter-based GUI with the following structure:

- `AIAuditAssistantGUI` class - Main GUI window
- `setup_ui()` - UI initialization
- `analyze()` - Analysis execution
- Background threading for non-blocking UI

**UI Components:**
- Configuration section (API key input)
- Document selection
- Query input
- Results display
- Action buttons (Analyze, Copy, Save, Clear)

---

## Adding Features

### Example: Add Document Export to PDF

1. **Add method to `audit_assistant.py`**
```python
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def export_to_pdf(analysis_text, filename):
    """Export analysis results to PDF"""
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "AI Audit Assistant Analysis")
    # ... add content
    c.save()
```

2. **Add button to `gui.py`**
```python
ttk.Button(button_frame, text="📄 Export to PDF", 
           command=self.export_pdf).pack(side=tk.LEFT, padx=5)
```

3. **Add export method**
```python
def export_pdf(self):
    content = self.results_text.get('1.0', tk.END)
    filename = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")]
    )
    if filename:
        export_to_pdf(content, filename)
```

4. **Update requirements.txt**
```
google-generativeai>=0.3.0
reportlab>=3.6.0
```

---

## Building and Packaging

### Create Executable

**Using build.ps1 (Windows):**
```powershell
.\build.ps1 exe
```

**Using command line:**
```bash
python -m PyInstaller gui.py -n "AIAuditAssistant" -i app_icon.ico --windowed -F
```

### Create Installer

**Using NSIS (requires NSIS installation):**
```powershell
.\build.ps1 installer
```

**Manual steps:**
1. Download and install [NSIS](https://nsis.sourceforge.io/)
2. Run: `makensis installer.nsi`

### Create Distribution ZIP

```powershell
.\build.ps1 zip
```

---

## Testing

### Unit Tests
Add tests in `tests/` directory:

```python
# tests/test_audit_assistant.py
import unittest
from audit_assistant import ai_audit_tool

class TestAuditAssistant(unittest.TestCase):
    def test_read_document(self):
        # Test implementation
        pass
    
    def test_configure_api(self):
        # Test implementation
        pass
```

Run tests:
```bash
python -m pytest tests/
```

### Manual Testing Checklist
- [ ] API configuration
- [ ] Document selection
- [ ] Analysis execution
- [ ] Results display
- [ ] Copy functionality
- [ ] Save functionality
- [ ] Error handling

---

## Code Style

### Python Style Guide
Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/):

```python
# Good
def analyze_document(path: str, query: str) -> str:
    """Analyze a document and return insights."""
    result = process(path, query)
    return result

# Avoid
def analyze(p,q):
    return process(p,q)
```

### Naming Conventions
- **Functions/Variables**: `snake_case`
- **Classes**: `PascalCase`
- **Constants**: `UPPER_SNAKE_CASE`

### Documentation
Every function should have:
```python
def my_function(param: str) -> bool:
    """
    One-line description.
    
    Extended description if needed.
    
    Args:
        param: Description of parameter
        
    Returns:
        Description of return value
        
    Raises:
        ExceptionType: When exception occurs
    """
```

---

## Version Management

### Semantic Versioning
Format: `MAJOR.MINOR.PATCH`

- `MAJOR`: Breaking changes
- `MINOR`: New features (backwards compatible)
- `PATCH`: Bug fixes

### Release Process

1. **Update version**
   - `setup.py`: Update version string
   - `README.md`: Update version in badge

2. **Create release commit**
```bash
git commit -m "Release v1.0.1"
```

3. **Create git tag**
```bash
git tag -a v1.0.1 -m "Version 1.0.1"
git push origin v1.0.1
```

4. **GitHub Actions** automatically builds and releases

---

## Debugging

### Enable Verbose Logging
```python
logging.basicConfig(level=logging.DEBUG)
```

### Common Issues

**Issue**: API key not working
- Solution: Verify key in [Google AI Studio](https://aistudio.google.com/app/apikey)

**Issue**: Document not found
- Solution: Check file path, ensure file exists with read permissions

**Issue**: GUI not responding
- Solution: Check for blocking operations in main thread

---

## Dependencies

### Core Dependencies
- `google-generativeai` - AI API integration
- `tkinter` - GUI (included with Python)

### Optional Dependencies
- `pyinstaller` - Build executables
- `pillow` - Image processing
- `pytest` - Testing

### Updating Dependencies
```bash
pip install -U -r requirements.txt
```

---

## Performance Optimization

### Analysis Speed
- Document preprocessing is fast
- API call is the bottleneck
- Consider caching for repeated queries

### Memory Usage
- GUI uses minimal memory
- Tkinter is lightweight
- Large documents may require more RAM

### Recommended Optimizations
- Implement result caching
- Add batch processing
- Use async API calls (future)

---

## Contribution Guidelines

### Before Contributing
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make changes with descriptive commits
4. Test thoroughly
5. Create pull request with detailed description

### Pull Request Checklist
- [ ] Code follows PEP 8
- [ ] Functions have docstrings
- [ ] All tests pass
- [ ] No breaking changes
- [ ] Documentation updated
- [ ] Version bumped appropriately

---

## Troubleshooting

### Build Issues

**PyInstaller timeout**
- Use `--onedir` instead of `-F` for faster builds
- Increase timeout in CI/CD

**Missing dependencies in executable**
- Add to `hiddenimports` in spec file
- Use `--collect-all` flag

### Runtime Issues

**Module not found errors**
- Ensure all packages in requirements.txt
- Check virtual environment activation

**Tkinter not found**
- Windows/macOS: Included with Python
- Linux: `sudo apt-get install python3-tk`

---

## Resources

- [Google Generative AI API](https://ai.google.dev/)
- [Python Documentation](https://docs.python.org/3/)
- [Tkinter Tutorial](https://docs.python.org/3/library/tkinter.html)
- [PyInstaller Documentation](https://pyinstaller.org/)

---

## License

This project is licensed under the MIT License. See [LICENSE.txt](LICENSE.txt) for details.

---

## Support

For questions or issues:
1. Check existing [GitHub Issues](https://github.com/shevaughn101/audit_assistant/issues)
2. Create detailed issue with reproduction steps
3. Include system info and error messages

---

**Last Updated**: May 2026  
**Maintainer**: Shevaughn
