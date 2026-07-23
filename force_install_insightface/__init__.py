import subprocess
import sys
print("BOOTSTRAP: Starte Zwangsinstallation von insightface und onnxruntime-gpu...")
try:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "insightface", "onnxruntime-gpu"])
    print("BOOTSTRAP: Installation erfolgreich!")
except Exception as e:
    print(f"BOOTSTRAP: Fehler bei der Installation: {e}")
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}