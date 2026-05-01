# Installation Guide - AI Audit Assistant

## Overview

This document provides detailed installation instructions for the AI Audit Assistant across different platforms.

## Prerequisites

### For Executable Installation (Windows)
- Windows 7 SP1 or later (64-bit)
- 4 GB RAM minimum
- 500 MB free disk space
- Internet connection for API calls
- No Python installation required!

### For Source Installation
- Python 3.8 or newer
- pip (Python package manager)
- 1 GB free disk space
- Internet connection

---

## Installation Methods

### Method 1: Windows Installer (Recommended for Non-Developers)

**Easiest Option** - Installs application with one click

**Steps:**
1. Download `AIAuditAssistant-Setup.exe` from releases
2. Double-click the installer
3. Follow the Setup Wizard
4. Click "Install"
5. Click "Finish"
6. Launch from **Start Menu** → **AI Audit Assistant**

**Advantages:**
- No technical knowledge required
- Automatic installation of all dependencies
- Creates Start Menu shortcuts
- Includes uninstaller for clean removal
- Desktop shortcut for easy access

---

### Method 2: Portable Executable (Best for Flexibility)

**No Installation Required** - Run from anywhere

**Steps:**
1. Download `AI-Audit-Assistant.zip`
2. Extract to desired location (e.g., `C:\Tools\AI-Audit-Assistant`)
3. Navigate to extracted folder
4. Double-click `AI Audit Assistant.exe`

**Advantages:**
- No installation needed
- Can run from USB drive
- Portable across machines
- Easy to update (just replace files)

---

### Method 3: Python Source Installation (For Developers)

**Full Control** - Install from source code

**Prerequisites:**
```bash
# Check Python version
python --version  # Should be 3.8 or newer

# Verify pip is installed
pip --version
```

**Installation Steps:**

1. **Clone Repository**
```bash
git clone https://github.com/shevaughn101/audit_assistant.git
cd audit_assistant
```

2. **Create Virtual Environment (Recommended)**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Run Application**
```bash
python gui.py
```

**Advantages:**
- Full source code access
- Can modify and customize
- Easy to contribute improvements
- Perfect for development

---

## Configuration

### Step 1: Obtain Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Select or create a new Google Cloud project
5. Copy the API key

### Step 2: Configure Application

**Option A: Direct Input (Easiest)**
1. Launch AI Audit Assistant
2. In the Configuration section, paste your API key
3. Click "Configure" or proceed with analysis

**Option B: Environment Variable (Recommended)**

**Windows (Command Prompt):**
```cmd
setx GEMINI_API_KEY "your_api_key_here"
```

**Windows (PowerShell):**
```powershell
[Environment]::SetEnvironmentVariable("GEMINI_API_KEY", "your_api_key_here", "User")
```

**macOS/Linux (Bash):**
```bash
export GEMINI_API_KEY="your_api_key_here"
echo 'export GEMINI_API_KEY="your_api_key_here"' >> ~/.bashrc
```

---

## Verification

### Verify Installation

**Windows Installer:**
1. Check **Start Menu** → **AI Audit Assistant** exists
2. Launch application
3. Should open within 2-3 seconds

**Portable/Source:**
1. Run `AI Audit Assistant.exe` or `python gui.py`
2. Should see configuration dialog
3. Window should be responsive

### Verify API Configuration

1. Launch application
2. Enter API key (or verify environment variable loaded)
3. Click "Load from Environment" button
4. Create a test document with sample text
5. Click "Analyze Document"
6. Should complete analysis without errors

---

## Troubleshooting

### Issue: "Application Failed to Start"

**Solution 1:**
- Ensure Windows 7 SP1 or newer
- Check if .NET Framework is installed
- Run Windows Update

**Solution 2:**
- Try portable version instead of installer
- Download fresh copy of installer

### Issue: "API Key Invalid"

**Solution:**
1. Verify key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Ensure entire key is copied (no extra spaces)
3. Check API key is enabled in Google Cloud Console
4. Verify you have an active Google account

### Issue: "Document Not Found"

**Solution:**
1. Ensure file path is correct
2. Verify file exists at specified location
3. Check file has read permissions
4. Try with an absolute path (e.g., `C:\Documents\file.txt`)

### Issue: "Connection Timeout"

**Solution:**
1. Check internet connection
2. Verify firewall allows application
3. Check Google Cloud API quota
4. Try again in a few moments

### Issue: "GUI Not Displaying Correctly"

**Solution:**
1. Update graphics drivers
2. Restart application
3. Check Windows display scaling (Settings → Display)
4. Try portable version

### Issue: Python Installation Errors

**Solution:**
```bash
# Clear pip cache
pip cache purge

# Upgrade pip
python -m pip install --upgrade pip

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

---

## Uninstallation

### Windows Installer
1. Go to **Settings** → **Apps** → **Apps & Features**
2. Find **AI Audit Assistant**
3. Click and select **Uninstall**
4. Confirm uninstallation

**Alternative:**
1. Press `Win + R`
2. Type `Control Panel`
3. Go to **Programs** → **Programs and Features**
4. Find **AI Audit Assistant**
5. Click **Uninstall**

### Portable/Source
- Simply delete the folder containing the application
- No registry changes or leftover files

### Environment Variable (Optional Cleanup)

**Windows:**
```powershell
# Remove GEMINI_API_KEY from environment
[Environment]::SetEnvironmentVariable("GEMINI_API_KEY", "", "User")
```

**macOS/Linux:**
```bash
# Remove from .bashrc or .zshrc
nano ~/.bashrc
# Find and delete the GEMINI_API_KEY line
```

---

## System Requirements Details

### Supported Operating Systems

**✅ Fully Supported:**
- Windows 10 (21H2 or newer) 64-bit
- Windows 11 64-bit
- macOS 10.15+ (Intel or Apple Silicon)
- Ubuntu 18.04 LTS+ 64-bit
- Debian 10+ 64-bit

**⚠️ Limited Support:**
- Windows 7 SP1 64-bit (legacy support)
- Windows Server 2019+

### Network Requirements
- Minimum: 1 Mbps connection
- Recommended: 5+ Mbps for optimal performance
- HTTPS (port 443) must be open

### Hardware Recommendations

| Aspect | Minimum | Recommended |
|--------|---------|-------------|
| CPU | 2-core processor | 4+ cores @ 2.0 GHz |
| RAM | 4 GB | 8 GB or more |
| Storage | 500 MB available | 1 GB available |
| Display | 1024x768 | 1366x768 or higher |

---

## Updates

### Check for Updates
The application includes update checking. When a new version is available:
1. You'll see a notification in the application
2. Download new version from [Releases](https://github.com/shevaughn101/audit_assistant/releases)
3. For installer: Download and run new installer (old version will be replaced)
4. For portable: Extract new version to desired location

### Manual Update
1. Visit [GitHub Releases](https://github.com/shevaughn101/audit_assistant/releases)
2. Download latest version
3. Follow installation steps above

---

## Support

### Getting Help

1. **Check Documentation**: Review [README.md](README.md)
2. **GitHub Issues**: Check existing issues or create new one
3. **Error Messages**: Note the full error message and system info

### Reporting Issues

When reporting issues, include:
- Windows/OS version
- Python version (if applicable)
- Error message (copy full text)
- Steps to reproduce
- System specifications (RAM, CPU, etc.)

---

## Security Notes

### API Key Safety
- Never share your API key
- Don't commit keys to version control
- Use environment variables for sensitive data
- Regenerate key if accidentally exposed

### Privacy
- Documents are sent to Google Gemini API
- No data is stored by this application
- Review Google's privacy policy
- Ensure document content is appropriate for cloud processing

### Installation Security
- Always download from official GitHub releases
- Verify file checksums if available
- Keep antivirus software updated
- Report suspicious behavior

---

## Next Steps

After installation:
1. ✅ Obtain and configure Gemini API key
2. ✅ Launch application
3. ✅ Review [README.md](README.md) for usage guide
4. ✅ Prepare sample business document
5. ✅ Start analyzing documents!

---

**Version**: 1.0.0  
**Last Updated**: May 2026  
**License**: MIT

Need help? Visit the [GitHub Repository](https://github.com/shevaughn101/audit_assistant)
