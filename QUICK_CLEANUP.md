# Quick Git Cleanup - Copy-Paste Commands

## ✅ Updated .gitignore

The `.gitignore` file has been updated to exclude:
- `*.h5` - All model files
- `*.weights` - Weight files (YOLOv3)
- `*.cfg` - Configuration files  
- `**/dataset/` - All dataset directories
- `media/` - User uploads directory
- Large video files (`.mp4`, `.avi`, etc.)
- Dataset images (only in dataset folders)

---

## 📋 Files to Remove from Git Tracking

### Critical (>100MB - GitHub Rejects):
- ✅ `yolov3.weights` - **237MB** ⚠️ MUST REMOVE

### Large Files (<100MB but still large):
- ✅ `wind animal class/wind animal class/wild_model.h5` - 86MB
- ✅ `wind animal class/wind animal class/densnet_wild.h5` - 29MB
- ✅ `wind animal class/wind animal class/mobilnet.h5` - 11MB
- ✅ `wind animal class/wind animal class/dataset/` - 24MB (directory)
- ✅ `yolov3.cfg` - 8.1KB (related file)
- ✅ `media/` - 8.1MB (user uploads)

---

## 🚀 Commands to Clean Local Git History (NO PUSH)

### Step 1: Remove Files from Git Index

```bash
cd "/Users/mohitreddy/Downloads/HV 102 -  Animal Detection Using OpnCV and Deep Learning"

# Remove large weight file (237MB - GitHub rejects this)
git rm --cached yolov3.weights

# Remove config file
git rm --cached yolov3.cfg

# Remove all .h5 model files
git rm --cached "wind animal class/wind animal class/wild_model.h5"
git rm --cached "wind animal class/wind animal class/densnet_wild.h5"
git rm --cached "wind animal class/wind animal class/mobilnet.h5"

# Remove dataset directory
git rm --cached -r "wind animal class/wind animal class/dataset/"

# Remove media directory
git rm --cached -r media/

# Add updated .gitignore
git add .gitignore

# Commit changes
git commit -m "Remove large files from Git tracking and update .gitignore"
```

### Step 2: Clean Git History (Remove from All Commits)

**Option A: Using git filter-repo (Recommended)**

```bash
# Install if needed: pip install git-filter-repo

# Remove yolov3.weights from entire history
git filter-repo --path yolov3.weights --invert-paths

# Remove all .h5 files from history
git filter-repo --path-glob '*.h5' --invert-paths

# Remove dataset from history
git filter-repo --path "wind animal class/wind animal class/dataset" --invert-paths

# Remove media from history
git filter-repo --path media --invert-paths

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive
```

**Option B: Using git filter-branch (If filter-repo unavailable)**

```bash
# Remove yolov3 files
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch yolov3.weights yolov3.cfg" \
  --prune-empty --tag-name-filter cat -- --all

# Remove .h5 files
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch 'wind animal class/wind animal class/*.h5'" \
  --prune-empty --tag-name-filter cat -- --all

# Remove dataset
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch -r 'wind animal class/wind animal class/dataset'" \
  --prune-empty --tag-name-filter cat -- --all

# Remove media
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch -r media" \
  --prune-empty --tag-name-filter cat -- --all

# Clean up
git reflog expire --expire=now --all
git gc --prune=now --aggressive
```

### Step 3: Verify

```bash
# Check no large files are tracked
git ls-files | grep -E "\.(h5|weights|cfg)$"
git ls-files | grep dataset
git ls-files | grep "^media/"

# Should return empty or minimal results

# Verify local files still exist (they should!)
ls -lh yolov3.weights
ls -lh "wind animal class/wind animal class/wild_model.h5"
```

---

## 📝 Next Steps You Must Do Manually

1. **Verify Everything Works**
   - Check that files are removed from Git but exist locally
   - Test your application still works
   - Verify `.gitignore` is working

2. **Update README.md**
   Add a note about large files:
   ```markdown
   ## Large Files
   The following files are not included in this repository:
   - `yolov3.weights` (237MB) - Download separately
   - Model files (`.h5`) - Located in `wind animal class/`
   - Dataset files - Located in `wind animal class/wind animal class/dataset/`
   ```

3. **When Ready to Push** (After verification):
   ```bash
   # Final check
   git status
   git ls-files | xargs ls -lh | awk '$5 > 100000000'
   
   # If all good, then push
   # git push origin main
   ```

---

## ⚠️ Important Notes

- ✅ Files are **NOT deleted** from your local filesystem
- ✅ Only removed from Git tracking
- ✅ `.gitignore` will prevent them from being added again
- ⚠️ **DO NOT PUSH** until you've verified everything works
- ⚠️ If you've already pushed, you'll need to force push (coordinate with team)

---

**Ready to execute - NO PUSH COMMANDS INCLUDED**

