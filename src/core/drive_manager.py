import os
import subprocess

class DriveManager:
    def __init__(self):
        self.system_drive = self.get_system_drive()

    def get_system_drive(self):
        """Detect the drive where OS is installed (Linux example)."""
        try:
            root_mount = '/'
            cmd = f"df {root_mount} | tail -1 | awk '{{print $1}}'"
            system_drive = subprocess.check_output(cmd, shell=True).decode().strip()
            if system_drive.startswith('/dev/'):
                return system_drive
            return None
        except Exception as e:
            print(f"[Error] Detecting system drive: {e}")
            return None

    def detect_all_drives(self):
        """Return list of drives with metadata."""
        drives = []
        try:
            lsblk_cmd = "lsblk -o NAME,TYPE,SIZE,MODEL -d -n"
            output = subprocess.check_output(lsblk_cmd, shell=True).decode().strip()
            for line in output.split('\n'):
                name, dtype, size, model = line.split(None, 3)
                if dtype == 'disk':
                    path = f"/dev/{name}"
                    drives.append({
                        "path": path,
                        "type": self.identify_drive_type(path),
                        "size": size,
                        "model": model,
                        "system_drive": (path == self.system_drive)
                    })
            return drives
        except Exception as e:
            print(f"[Error] Detecting drives: {e}")
            return drives

    def identify_drive_type(self, drive):
        """Detect HDD or SSD (Linux)."""
        rotational_file = f"/sys/block/{os.path.basename(drive)}/queue/rotational"
        try:
            with open(rotational_file, 'r') as f:
                rotational = f.read().strip()
                return "HDD" if rotational == "1" else "SSD"
        except:
            return "Unknown"

    def validate_safety(self, drive):
        """Ensure system drive is not wiped."""
        if drive.get("system_drive"):
            print(f"[Warning] {drive['path']} is system drive — skipping!")
            return False
        return True

# ==========================
# Quick Test
# ==========================
if __name__ == "__main__":
    dm = DriveManager()
    drives = dm.detect_all_drives()
    print("Detected Drives:")
    for d in drives:
        safe = dm.validate_safety(d)
        print(f"{d} | Safe to wipe: {safe}")
