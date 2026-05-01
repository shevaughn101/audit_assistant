# Build Script for AI Audit Assistant
# This script creates distribution packages

param(
    [string]$Action = "build",
    [switch]$Verbose
)

$ErrorActionPreference = "Stop"

function Write-Header {
    param([string]$Message)
    Write-Host ""
    Write-Host "=" * 60 -ForegroundColor Cyan
    Write-Host $Message -ForegroundColor Cyan
    Write-Host "=" * 60 -ForegroundColor Cyan
}

function Write-Success {
    param([string]$Message)
    Write-Host "✓ $Message" -ForegroundColor Green
}

function Write-Error {
    param([string]$Message)
    Write-Host "✗ $Message" -ForegroundColor Red
}

function Test-Python {
    try {
        $version = python --version 2>&1
        Write-Success "Python found: $version"
        return $true
    } catch {
        Write-Error "Python not found. Please install Python 3.8+"
        return $false
    }
}

function Install-Dependencies {
    Write-Header "Installing Dependencies"
    
    $packages = @(
        "google-generativeai>=0.3.0",
        "pyinstaller",
        "pillow"
    )
    
    foreach ($package in $packages) {
        Write-Host "Installing $package..."
        pip install -q $package
        Write-Success "Installed: $package"
    }
}

function Build-Executable {
    Write-Header "Building Executable"
    
    if (-not (Test-Path "gui.spec")) {
        Write-Error "gui.spec not found"
        return $false
    }
    
    Write-Host "Running PyInstaller..."
    python -m PyInstaller gui.spec --distpath dist --workpath build -y
    
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Executable built successfully"
        return $true
    } else {
        Write-Error "Failed to build executable"
        return $false
    }
}

function Create-Icon {
    Write-Header "Creating Application Icon"
    
    if (Test-Path "app_icon.ico") {
        Write-Success "Icon already exists"
        return $true
    }
    
    Write-Host "Generating icon..."
    python create_icon.py
    
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Icon created successfully"
        return $true
    } else {
        Write-Error "Failed to create icon"
        return $false
    }
}

function Create-Installer {
    Write-Header "Creating Windows Installer"
    
    $nsis = "C:\Program Files (x86)\NSIS\makensis.exe"
    
    if (-not (Test-Path $nsis)) {
        Write-Error "NSIS not found. Install NSIS from https://nsis.sourceforge.io/Download"
        Write-Host "Alternative: Create a zip archive instead"
        return $false
    }
    
    Write-Host "Creating NSIS installer..."
    & $nsis /V4 installer.nsi
    
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Installer created: AIAuditAssistant-Setup.exe"
        return $true
    } else {
        Write-Error "Failed to create installer"
        return $false
    }
}

function Create-Distribution {
    Write-Header "Creating Distribution Package"
    
    if (-not (Test-Path "dist\AI Audit Assistant")) {
        Write-Error "Executable not found. Run 'build' action first"
        return $false
    }
    
    $zipName = "AI-Audit-Assistant-v1.0.0.zip"
    
    Write-Host "Creating zip archive..."
    Compress-Archive -Path "dist\AI Audit Assistant\*" -DestinationPath $zipName -Force
    
    if (Test-Path $zipName) {
        $size = (Get-Item $zipName).Length / 1MB
        Write-Success "Distribution created: $zipName ($([math]::Round($size, 2)) MB)"
        return $true
    } else {
        Write-Error "Failed to create distribution"
        return $false
    }
}

function Create-Release-Package {
    Write-Header "Creating Release Package"
    
    Write-Host "Preparing release files..."
    
    # Create release directory
    if (Test-Path "release") {
        Remove-Item "release" -Recurse -Force
    }
    
    New-Item -ItemType Directory -Path "release" | Out-Null
    
    # Copy files
    Copy-Item "README.md" "release\"
    Copy-Item "LICENSE.txt" "release\" -ErrorAction SilentlyContinue
    Copy-Item "audit_assistant.py" "release\"
    Copy-Item "requirements.txt" "release\"
    
    # Copy executable
    if (Test-Path "dist\AI Audit Assistant") {
        Copy-Item "dist\AI Audit Assistant" "release\AI-Audit-Assistant-Portable" -Recurse
    }
    
    # Zip the release
    Compress-Archive -Path "release\*" -DestinationPath "AI-Audit-Assistant-Release.zip" -Force
    
    Write-Success "Release package created: AI-Audit-Assistant-Release.zip"
    
    # Cleanup
    Remove-Item "release" -Recurse -Force
}

function Cleanup {
    Write-Header "Cleaning Build Files"
    
    Remove-Item "build" -Recurse -ErrorAction SilentlyContinue
    Write-Success "Cleanup complete"
}

function Show-Help {
    Write-Host @"
AI Audit Assistant - Build Script

Usage: .\build.ps1 [action] [options]

Actions:
  build          - Full build: dependencies + executable + distribution
  exe            - Build executable only
  installer      - Create Windows installer (requires NSIS)
  release        - Create release package
  zip            - Create zip distribution
  clean          - Remove build artifacts
  help           - Show this help message

Options:
  -Verbose       - Show verbose output

Examples:
  .\build.ps1                    # Full build
  .\build.ps1 exe                # Build executable only
  .\build.ps1 installer          # Create installer
  .\build.ps1 clean              # Clean build files
"@
}

# Main execution
switch ($Action.ToLower()) {
    "build" {
        if (-not (Test-Python)) { exit 1 }
        Install-Dependencies
        Create-Icon
        if (Build-Executable) {
            Create-Distribution
            Write-Header "Build Complete"
            Write-Success "Ready for distribution!"
        }
    }
    
    "exe" {
        Create-Icon
        Build-Executable
    }
    
    "installer" {
        Create-Icon
        Build-Executable
        Create-Installer
    }
    
    "release" {
        Create-Distribution
        Create-Release-Package
    }
    
    "zip" {
        Create-Distribution
    }
    
    "clean" {
        Cleanup
    }
    
    "help" {
        Show-Help
    }
    
    default {
        Write-Error "Unknown action: $Action"
        Show-Help
        exit 1
    }
}

Write-Host ""
