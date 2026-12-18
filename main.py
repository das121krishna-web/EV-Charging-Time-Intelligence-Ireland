import subprocess
import sys

scripts = [
    "src/ocm_collector.py",
    "src/tomtom_collector.py",
    "src/data_cleaner.py",
    "src/database_import.py",
    "src/busiest_hour.py"
]

print("EV CHARGING TIME INTELLIGENCE PIPELINE")

for script in scripts:
    print(f"\nRunning {script}")
    subprocess.run([sys.executable, script], check=True)

print("\nPIPELINE COMPLETED SUCCESSFULLY")
