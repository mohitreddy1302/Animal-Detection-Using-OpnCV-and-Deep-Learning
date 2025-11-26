# Git Cleanup Commands - Remove Large Files

## ⚠️ IMPORTANT: Read Before Running

These commands will remove large files from Git tracking. They will NOT delete files from your local filesystem, only from Git.

**DO NOT RUN `git push` until you've verified everything is correct!**

---

## Updated .gitignore

The `.gitignore` file has been updated to exclude:
- `*.h5` - Model files
- `*.weights` - Weight files (YOLOv3)
- `*.cfg` - Configuration files
- `**/dataset/` - All dataset directories
- `media/` - Media uploads
- Large image/video files
- Archive files

---

## Files to Remove from Git Tracking

Based on analysis, these large files need to be removed:

### Large Model Files (>100MB):
- `yolov3.weights` (237MB) ⚠️ **CRITICAL - Over GitHub limit**
- `wind animal class/wind animal class/wild_model.h5` (86MB)
- `wind animal class/wind animal class/densnet_wild.h5` (29MB)
- `wind animal class/wind animal class/mobilnet.h5` (11MB)

### Configuration Files:
- `yolov3.cfg` (8.1KB - small but related)

### Dataset Directory:
- `wind animal class/wind animal class/dataset/` (24MB - contains many image files)

### Media Directory:
- `media/` (8.1MB - user uploads)

### Assets (if too large):
- `assets/` (29MB - may contain large static files)

---

## Commands to Clean Local Git History (NO PUSH)

### Step 1: Remove Large Files from Git Index

```bash
# Navigate to project directory
cd "/Users/mohitreddy/Downloads/HV 102 -  Animal Detection Using OpnCV and Deep Learning"

# Remove model weight files
git rm --cached yolov3.weights
git rm --cached yolov3.cfg

# Remove all .h5 model files
git rm --cached "wind animal class/wind animal class/wild_model.h5"
git rm --cached "wind animal class/wind animal class/densnet_wild.h5"
git rm --cached "wind animal class/wind animal class/mobilnet.h5"

# Remove entire dataset directory
git rm --cached -r "wind animal class/wind animal class/dataset/"

# Remove media directory (user uploads)
git rm --cached -r media/

# Add updated .gitignore
git add .gitignore

# Commit the changes
git commit -m "Remove large files from Git tracking and update .gitignore"
```

### Step 2: Clean Git History (If Files Were Already Committed)

**Option A: Using git filter-repo (Recommended - More Powerful)**

First, install git-filter-repo if not already installed:
```bash
# macOS
brew install git-filter-repo

# Or via pip
pip install git-filter-repo
```

Then run:
```bash
# Remove yolov3.weights from entire history
git filter-repo --path yolov3.weights --invert-paths

# Remove all .h5 files from history
git filter-repo --path-glob '*.h5' --invert-paths

# Remove dataset directory from history
git filter-repo --path "wind animal class/wind animal class/dataset" --invert-paths

# Remove media directory from history
git filter-repo --path media --invert-paths

# Force garbage collection to clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive
```

**Option B: Using BFG Repo-Cleaner (Alternative)**

First, download BFG: https://rtyley.github.io/bfg-repo-cleaner/

```bash
# Create a backup first!
git clone --mirror . ../backup-repo.git

# Remove large files
java -jar bfg.jar --delete-files yolov3.weights
java -jar bfg.jar --delete-files "*.h5"
java -jar bfg.jar --delete-folders dataset
java -jar bfg.jar --delete-folders media

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive
```

**Option C: Manual History Rewrite (If above tools unavailable)**

```bash
# WARNING: This rewrites history - use with caution
# Remove from all commits
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch yolov3.weights yolov3.cfg" \
  --prune-empty --tag-name-filter cat -- --all

git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch -r 'wind animal class/wind animal class/*.h5'" \
  --prune-empty --tag-name-filter cat -- --all

git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch -r 'wind animal class/wind animal class/dataset'" \
  --prune-empty --tag-name-filter cat -- --all

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive
```

### Step 3: Verify Files Are Removed

```bash
# Check repository size
du -sh .git

# Verify large files are not tracked
git ls-files | grep -E "\.(h5|weights|cfg)$"
git ls-files | grep dataset
git ls-files | grep media/

# Should return empty or minimal results
```

### Step 4: Verify Local Files Still Exist

```bash
# These should still exist locally (not deleted)
ls -lh yolov3.weights
ls -lh "wind animal class/wind animal class/wild_model.h5"
ls -d "wind animal class/wind animal class/dataset"
ls -d media/
```

---

## Next Steps You Must Do Manually

### 1. **Verify Everything is Correct**
   - Check that large files are removed from Git but still exist locally
   - Verify `.gitignore` is working correctly
   - Test that your application still works with local files

### 2. **Create a README Note About Large Files**
   Add to your README.md:
   ```markdown
   ## Large Files Not Included
   
   The following large files are not included in this repository:
   - `yolov3.weights` (237MB) - Download from: [YOLOv3 official]
   - Model files (`.h5`) - Available in `wind animal class/wind animal class/`
   - Dataset files - Available in `wind animal class/wind animal class/dataset/`
   
   To use this project, download these files separately or use Git LFS.
   ```

### 3. **Option: Use Git LFS for Model Files (If You Want to Track Them)**
   ```bash
   # Install Git LFS
   git lfs install
   
   # Track large files with LFS
   git lfs track "*.h5"
   git lfs track "*.weights"
   git lfs track "*.cfg"
   
   # Add .gitattributes
   git add .gitattributes
   git commit -m "Add Git LFS tracking for large files"
   ```

### 4. **When Ready to Push (After Verification)**
   ```bash
   # Check status
   git status
   
   # Verify no large files
   git ls-files | xargs ls -lh | awk '$5 > 100000000'  # Files > 100MB
   
   # If everything looks good, then push
   # git push origin main
   ```

### 5. **Alternative: External Storage**
   - Upload large files to cloud storage (Google Drive, Dropbox, AWS S3)
   - Add download links in README
   - Create a setup script to download files automatically

---

## Quick Command Summary (Copy-Paste Ready)

```bash
# Step 1: Remove from index
cd "/Users/mohitreddy/Downloads/HV 102 -  Animal Detection Using OpnCV and Deep Learning"
git rm --cached yolov3.weights yolov3.cfg
git rm --cached "wind animal class/wind animal class/"*.h5
git rm --cached -r "wind animal class/wind animal class/dataset/"
git rm --cached -r media/
git add .gitignore
git commit -m "Remove large files from Git tracking and update .gitignore"

# Step 2: Clean history (choose one method above)

# Step 3: Verify
git ls-files | grep -E "\.(h5|weights|cfg)$"
du -sh .git
```

---

## ⚠️ Warnings

1. **Backup First**: Create a backup of your repository before cleaning history
2. **No Push Yet**: Do NOT push until you've verified everything works
3. **Local Files Safe**: These commands only remove from Git, not your local filesystem
4. **History Rewrite**: If you've already pushed, you'll need to force push (coordinate with team)
5. **Git LFS**: If you want to track large files, use Git LFS (has its own limits)

---

## Troubleshooting

### If `git filter-repo` not found:
```bash
pip install git-filter-repo
# Or use filter-branch method above
```

### If repository size still large:
```bash
git reflog expire --expire=now --all
git gc --prune=now --aggressive
du -sh .git  # Check size again
```

### If files still showing in `git ls-files`:
```bash
# Make sure .gitignore patterns are correct
git check-ignore -v yolov3.weights
# Should show which pattern matches
```

---

**Last Updated:** November 26, 2025
**Status:** Ready to execute (NO PUSH COMMANDS INCLUDED)

