; NSIS Installer Script for AI Audit Assistant
; This script creates a professional Windows installer

!include "MUI2.nsh"
!include "x64.nsh"

; Application Information
!define PRODUCT_NAME "AI Audit Assistant"
!define PRODUCT_VERSION "1.0.0"
!define PRODUCT_PUBLISHER "Shevaughn"
!define PRODUCT_WEB_SITE "https://github.com/shevaughn101/audit_assistant"
!define PRODUCT_DIR_REGKEY "Software\Microsoft\Windows\CurrentVersion\App Paths\AI Audit Assistant.exe"
!define PRODUCT_UNINST_KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\${PRODUCT_NAME}"
!define PRODUCT_UNINST_ROOT_KEY "HKLM"

SetCompressor lzma

; Installer Settings
OutFile "AIAuditAssistant-Setup.exe"
InstallDir "$PROGRAMFILES\AI Audit Assistant"
ShowInstDetails show
ShowUnInstDetails show

; MUI Settings
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_LICENSE "LICENSE.txt"
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_LANGUAGE "English"

; Installation Section
Section "Install"
  SetOutPath "$INSTDIR"
  
  ; Copy application files
  File /r "dist\AI Audit Assistant\*.*"
  
  ; Create start menu shortcuts
  CreateDirectory "$SMPROGRAMS\AI Audit Assistant"
  CreateShortCut "$SMPROGRAMS\AI Audit Assistant\AI Audit Assistant.lnk" "$INSTDIR\AI Audit Assistant.exe"
  CreateShortCut "$SMPROGRAMS\AI Audit Assistant\Uninstall.lnk" "$INSTDIR\uninstall.exe"
  
  ; Create desktop shortcut
  CreateShortCut "$DESKTOP\AI Audit Assistant.lnk" "$INSTDIR\AI Audit Assistant.exe"
  
  ; Create registry entries
  WriteRegStr HKLM "${PRODUCT_DIR_REGKEY}" "" "$INSTDIR\AI Audit Assistant.exe"
  WriteRegStr ${PRODUCT_UNINST_ROOT_KEY} "${PRODUCT_UNINST_KEY}" "DisplayName" "${PRODUCT_NAME}"
  WriteRegStr ${PRODUCT_UNINST_ROOT_KEY} "${PRODUCT_UNINST_KEY}" "UninstallString" "$INSTDIR\uninstall.exe"
  WriteRegStr ${PRODUCT_UNINST_ROOT_KEY} "${PRODUCT_UNINST_KEY}" "DisplayVersion" "${PRODUCT_VERSION}"
  WriteRegStr ${PRODUCT_UNINST_ROOT_KEY} "${PRODUCT_UNINST_KEY}" "URLInfoAbout" "${PRODUCT_WEB_SITE}"
  WriteRegStr ${PRODUCT_UNINST_ROOT_KEY} "${PRODUCT_UNINST_KEY}" "Publisher" "${PRODUCT_PUBLISHER}"
  
  ; Create uninstaller
  WriteUninstaller "$INSTDIR\uninstall.exe"
SectionEnd

; Uninstaller Section
Section "Uninstall"
  RMDir /r "$SMPROGRAMS\AI Audit Assistant"
  RMDir /r "$INSTDIR"
  DeleteRegKey ${PRODUCT_UNINST_ROOT_KEY} "${PRODUCT_UNINST_KEY}"
  DeleteRegKey HKLM "${PRODUCT_DIR_REGKEY}"
SectionEnd
