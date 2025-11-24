# Dental Clinic Management System - Cleanup Script
# Project Cleanup Tool

Write-Host "================================" -ForegroundColor Cyan
Write-Host "   Project Cleanup Tool" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Old files to delete
$oldFiles = @(
    "test_mysql_connection.py",
    "setup_database.py",
    "update_passwords.py",
    "reset_mysql_password.bat"
)

# Delete old MySQL files
Write-Host "1. Removing old MySQL files..." -ForegroundColor Yellow
$deletedFiles = 0
foreach ($file in $oldFiles) {
    if (Test-Path $file) {
        Remove-Item $file -Force
        Write-Host "   Deleted: $file" -ForegroundColor Green
        $deletedFiles++
    }
}
if ($deletedFiles -eq 0) {
    Write-Host "   No old files to delete" -ForegroundColor Gray
}
Write-Host ""

# Delete build directories
Write-Host "2. Removing build directories..." -ForegroundColor Yellow
$buildDirs = @("build", "dist")
$deletedDirs = 0
foreach ($dir in $buildDirs) {
    if (Test-Path $dir) {
        Remove-Item -Recurse -Force $dir
        Write-Host "   Deleted folder: $dir/" -ForegroundColor Green
        $deletedDirs++
    }
}
if ($deletedDirs -eq 0) {
    Write-Host "   No build directories to delete" -ForegroundColor Gray
}
Write-Host ""

# Delete __pycache__ directories
Write-Host "3. Removing __pycache__ directories..." -ForegroundColor Yellow
$pycacheDirs = Get-ChildItem -Recurse -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue
if ($pycacheDirs) {
    $pycacheCount = 0
    foreach ($dir in $pycacheDirs) {
        Remove-Item -Recurse -Force $dir.FullName
        $pycacheCount++
    }
    Write-Host "   Deleted $pycacheCount __pycache__ directories" -ForegroundColor Green
} else {
    Write-Host "   No __pycache__ directories found" -ForegroundColor Gray
}
Write-Host ""

# Delete .pyc files
Write-Host "4. Removing .pyc files..." -ForegroundColor Yellow
$pycFiles = Get-ChildItem -Recurse -Filter "*.pyc" -ErrorAction SilentlyContinue
if ($pycFiles) {
    $pycCount = 0
    foreach ($file in $pycFiles) {
        Remove-Item -Force $file.FullName
        $pycCount++
    }
    Write-Host "   Deleted $pycCount .pyc files" -ForegroundColor Green
} else {
    Write-Host "   No .pyc files found" -ForegroundColor Gray
}
Write-Host ""

# Show project statistics
Write-Host "================================" -ForegroundColor Cyan
Write-Host "   Project Statistics" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

# Count Python files
$pyFiles = (Get-ChildItem -Recurse -Filter "*.py" | Where-Object { $_.DirectoryName -notmatch "__pycache__" }).Count
Write-Host "Python files: $pyFiles" -ForegroundColor White

# Count documentation files
$docFiles = (Get-ChildItem -Filter "*.md").Count + (Get-ChildItem -Filter "*.txt").Count
Write-Host "Documentation files: $docFiles" -ForegroundColor White

# Project size
$projectSize = (Get-ChildItem -Recurse -File | Where-Object { 
    $_.DirectoryName -notmatch "(build|dist|__pycache__|backups)" -and
    $_.Extension -ne ".db"
} | Measure-Object -Property Length -Sum).Sum
$projectSizeMB = [math]::Round($projectSize / 1MB, 2)
Write-Host "Project size: $projectSizeMB MB" -ForegroundColor White

# Database size
if (Test-Path "database\dental_clinic.db") {
    $dbSize = (Get-Item "database\dental_clinic.db").Length
    $dbSizeKB = [math]::Round($dbSize / 1KB, 2)
    Write-Host "Database size: $dbSizeKB KB" -ForegroundColor White
}

# Backup count
if (Test-Path "database\backups") {
    $backupCount = (Get-ChildItem "database\backups" -Filter "*.db").Count
    Write-Host "Backups: $backupCount" -ForegroundColor White
}

Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "Cleanup completed successfully!" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Ask about building
$buildChoice = Read-Host "Do you want to build the application now? (y/n)"
if ($buildChoice -eq "y" -or $buildChoice -eq "Y") {
    Write-Host ""
    Write-Host "Starting build process..." -ForegroundColor Yellow
    python build_exe.py
} else {
    Write-Host ""
    Write-Host "You can build later by running:" -ForegroundColor Cyan
    Write-Host "  python build_exe.py" -ForegroundColor White
}

Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
