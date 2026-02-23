from pathlib import Path
import shutil

logs_dir = Path("logs")
success_dir = Path("SUCCESSFUL")
bad_dir = Path("BAD")

success_dir.mkdir(exist_ok=True)
bad_dir.mkdir(exist_ok=True)

for f in logs_dir.glob("*.txt"):
    text = f.read_text(errors="ignore")  # handle weird encodings
    target = success_dir if "successful" in text else bad_dir
    shutil.move(str(f), str(target / f.name))