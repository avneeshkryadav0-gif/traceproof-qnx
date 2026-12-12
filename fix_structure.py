import os
import shutil

# The exact structure you want to keep
target_structure = {
    "README.md": "file",
    "LICENSE": "file",
    ".gitignore": "file",
    "generate_cycle.py": "file",
    "generate_deadlock.py": "file",
    "generate_prio.py": "file",
    
    "fixtures": "dir",
    "fixtures/clean_baseline.kev": "file",
    "fixtures/ipc_cycle.kev": "file",
    "fixtures/ipc_deadlock.kev": "file",
    "fixtures/prio_inversion.kev": "file",
    
    "traceproof": "dir",
    "traceproof/__init__.py": "file",
    "traceproof/cli.py": "file",
    
    "traceproof/kev": "dir",
    "traceproof/kev/__init__.py": "file",
    "traceproof/kev/decoder.py": "file",
    "traceproof/kev/schema.py": "file",
    
    "traceproof/analysis": "dir",
    "traceproof/analysis/__init__.py": "file",
    "traceproof/analysis/findings.py": "file",
    "traceproof/analysis/latency.py": "file",
    "traceproof/analysis/deadlock.py": "file",
    "traceproof/analysis/prio_inversion.py": "file",
    
    "traceproof/report": "dir",
    "traceproof/report/__init__.py": "file",
    "traceproof/report/html_report.py": "file",
    
    "codelab": "dir",
    "codelab/README.md": "file",
    "codelab/01-anatomy.md": "file",
    
    "scenarios": "dir",
    "scenarios/ipc-deadlock": "dir",
    "scenarios/ipc-deadlock/main.c": "file",
    "scenarios/ipc-deadlock/Makefile": "file"
}

# Folders/Files to NEVER delete
protected = [".git", ".github", "fix_structure.py", "__pycache__"]

def clean_and_sync():
    print("1. Deleting excess files and folders...")
    
    # Walk bottom-up so we can delete empty directories
    for root, dirs, files in os.walk(".", topdown=False):
        for name in files:
            filepath = os.path.join(root, name)
            rel_path = os.path.relpath(filepath, ".").replace("\\", "/")
            
            # Skip protected files
            if any(p in rel_path for p in protected):
                continue
                
            if rel_path not in target_structure:
                print(f"  [-] Deleting file: {rel_path}")
                os.remove(filepath)
                
        for name in dirs:
            dirpath = os.path.join(root, name)
            rel_path = os.path.relpath(dirpath, ".").replace("\\", "/")
            
            # Skip protected directories
            if any(p in rel_path for p in protected):
                continue
                
            if rel_path not in target_structure:
                print(f"  [-] Deleting folder: {rel_path}")
                shutil.rmtree(dirpath, ignore_errors=True)

    print("\n2. Creating missing folders and files...")
    for path, type_ in target_structure.items():
        if type_ == "dir":
            os.makedirs(path, exist_ok=True)
        elif type_ == "file":
            if not os.path.exists(path):
                print(f"  [+] Creating empty file: {path}")
                open(path, 'a').close()
                
    print("\n✅ Structure perfectly synced!")

if __name__ == "__main__":
    clean_and_sync()