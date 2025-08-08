# PowerShell script to set up GitHub remote and push
# Run this after creating your GitHub repository

Write-Host "🚀 Setting up GitHub remote..." -ForegroundColor Cyan

# Replace 'your-github-username' with your actual GitHub username
$githubUsername = "Smugcurve13"
$repoName = "youtube-music-terminal"
$remoteUrl = "git@github.com:$githubUsername/$repoName.git"

Write-Host "Adding remote origin: $remoteUrl" -ForegroundColor Yellow
git remote add origin $remoteUrl

Write-Host "Pushing to GitHub..." -ForegroundColor Green
git branch -M main
git push -u origin main

Write-Host "✅ Repository successfully pushed to GitHub!" -ForegroundColor Green
Write-Host "🌐 View your repository at: https://github.com/$githubUsername/$repoName" -ForegroundColor Cyan
