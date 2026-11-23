# Set up your laptop (week 1)

Do this once, before Session 1. It takes about 30 minutes. Everything is free.

## 1. A GitHub account
1. Go to github.com and choose **Sign up**. Use your own email.
2. Check your email and confirm the account.
3. Send your GitHub username to your teacher. You will get an invitation to the course repository. Accept it.

## 2. GitHub Desktop
1. Go to desktop.github.com and download GitHub Desktop for Windows.
2. Install it, open it and choose **Sign in to GitHub.com**.

## 3. Python
1. Go to python.org/downloads and download Python 3.12 for Windows.
2. Run the installer. On the first screen, tick **Add python.exe to PATH**. Then click **Install Now**.

## 4. VS Code
1. Go to code.visualstudio.com and download Visual Studio Code. Install it.
2. Open VS Code. Click the Extensions icon on the left (four squares).
3. Search for **Python** (by Microsoft) and click **Install**.
4. Search for **Jupyter** (by Microsoft) and click **Install**.

## 5. Get the course files
1. In GitHub Desktop, choose **File > Clone repository**. Pick **python-for-supply-chain**. Choose a folder, for example Documents.
2. Click **Clone**.
3. Click **Repository > Open in Visual Studio Code**.

## 6. Install the Python libraries (once)
1. In VS Code, choose **Terminal > New Terminal**.
2. Type this and press Enter. Wait until it finishes.

```
py -m pip install pandas matplotlib seaborn ipykernel
```

## 7. Test
1. In VS Code, open the folder `week_1_python_basics`, then the folder for Session 1, then the notebook.
2. Click **Select Kernel** at the top right and choose **Python 3.12**.
3. Click the first code cell and press **Shift + Enter**. If a result appears under the cell, you are ready.

## Every week
Open GitHub Desktop, choose the repository, click **Fetch origin**, then **Pull origin**. The new session folder appears on your laptop.
