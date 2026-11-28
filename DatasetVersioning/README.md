# Assignment 1: Implement Dataset Versioning using DVC

This project demonstrates dataset versioning using **DVC (Data Version Control)** integrated with **Git** and a local DVC remote storage.

## Folder Structure

```text
DatasetVersioning/
├── data/
│   ├── .gitignore
│   ├── student.csv
│   └── student.csv.dvc
├── .dvc/
│   ├── .gitignore
│   └── config
├── .dvcignore
├── .git/
└── README.md
```

## Workflow Summary

1. **Initialize Git & DVC**: `git init` and `dvc init`
2. **Track Dataset (Version 1)**: Create `data/student.csv` (4 records) and track with `dvc add data/student.csv`
3. **Update Dataset (Version 2)**: Append `5,Neha,77`, re-run `dvc add data/student.csv`, and commit `.dvc` metadata to Git
4. **Version Switching**: Use `git checkout <commit_id>` + `dvc checkout` to restore Version 1
5. **Remote Storage & Recovery**: Configure `localstorage` (`../dvc-storage`), upload via `dvc push`, delete `data/student.csv`, and recover via `dvc pull`
