$ErrorActionPreference = "Stop"

if (Test-Path ".git") {
    Write-Host "Removing existing .git directory..."
    Remove-Item -Recurse -Force ".git"
} else {
    Write-Host ".git directory not found."
}

Write-Host "Initializing git..."
git init

Write-Host "Adding files..."
git add .

Write-Host "Committing..."
git commit -m "Initial commit for End to End AI Capstone"

Write-Host "Renaming branch to main..."
git branch -M main

Write-Host "Adding remote..."
git remote add origin https://github.com/hamid220-kamal/end-to-end-ai-capstone.git

Write-Host "Pushing to origin main..."
git push -u origin main

Write-Host "Done."
