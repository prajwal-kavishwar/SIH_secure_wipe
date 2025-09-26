import os
import subprocess

class DriveManager:
    def __init__(self):
        self.system_drive = self.get_system_drive()

    def get_system_drive(self):
        """
        Detect the drive where the OS is installed.
        Works for Linux (inside VM, Ubuntu).
        """
        try:
            root_mount = '/'
            cmd = f"df {root_mount} | tail -1 | awk '{{print $1}}'"
            system_drive = subprocess.check_output(cmd, shell=True).decode().strip()

            # Handle partitions like /dev/sda1 -> convert to /dev/sda
            if system_drive.startswith('/dev/'):
                base_drive = system_drive.rstrip("0123456789")
                return base_drive
            return None
        except Exception as e:
            print(f"[Error] Detecting system drive: {e}")
            return None

    def detect_all_drives(self):
        """
        Detect all drives (disks, not partitions) with metadata.
        Uses lsblk for Linux.
        """
        drives = []
        try:
            lsblk_cmd = "lsblk -o NAME,TYPE,SIZE,MODEL -d -n"
            output = subprocess.check_output(lsblk_cmd, shell=True).decode().strip()

            for line in output.split('\n'):
                parts = line.split(None, 3)
                if len(parts) < 3:
                    continue
                name, dtype, size = parts[0:3]
                model = parts[3] if len(parts) == 4 else "Unknown"

                if dtype == "disk":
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
        """
        Identify whether drive is HDD or SSD.
        Reads Linux sysfs rotational flag:
        - 1 = HDD (rotational)
        - 0 = SSD (non-rotational)
        """
        try:
            rotational_file = f"/sys/block/{os.path.basename(drive)}/queue/rotational"
            with open(rotational_file, 'r') as f:
                rotational = f.read().strip()
                return "HDD" if rotational == "1" else "SSD"
        except FileNotFoundError:
            return "Unknown"

    def validate_safety(self, drive):
        """
        Safety check: prevent wiping the system drive.
        """
        if drive.get("system_drive"):
            print(f"[WARNING] {drive['path']} is the system drive — SKIPPING for safety.")
            return False
        return True


# ==========================
# Quick Test (Run standalone)
# ==========================
if __name__ == "__main__":
    dm = DriveManager()
    drives = dm.detect_all_drives()
    print("Detected Drives:")
    for d in drives:
        safe = dm.validate_safety(d)
        print(f"{d} | Safe to wipe: {safe}")
