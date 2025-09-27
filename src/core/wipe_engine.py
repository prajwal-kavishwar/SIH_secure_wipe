"""
import os
import subprocess

class WipeEngine:
    def __init__(self, drive_path):
        self.drive_path = drive_path

    def single_pass_wipe(self):
    
        #Perform a single-pass wipe using 'dd'.
        #Overwrites the entire drive with random data.
        
        print(f"\n[INFO] Starting single-pass wipe on {self.drive_path}...")
        try:
            # Command explanation:
            # if=/dev/urandom → input is random data
            # of=<drive> → output is the drive
            # bs=1M → block size 1 MB
            # status=progress → show progress
            cmd = [
                "sudo", "dd",
                "if=/dev/urandom",
                f"of={self.drive_path}",
                "bs=1M",
                "status=progress"
            ]

            subprocess.run(cmd, check=True)
            print(f"[SUCCESS] Drive {self.drive_path} wiped successfully.")
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Wiping failed: {e}")
        except Exception as e:
            print(f"[ERROR] Unexpected issue: {e}")

    def quick_zero_fill(self):
        
        #Faster alternative: overwrite with zeros.
        #Less secure than random overwrite, but much faster.
        
        print(f"\n[INFO] Starting zero-fill wipe on {self.drive_path}...")
        try:
            cmd = [
                "sudo", "dd",
                "if=/dev/zero",
                f"of={self.drive_path}",
                "bs=1M",
                "status=progress"
            ]
            subprocess.run(cmd, check=True)
            print(f"[SUCCESS] Drive {self.drive_path} zero-filled.")
        except Exception as e:
            print(f"[ERROR] Zero-fill failed: {e}")

"""
import os
import subprocess

class WipeEngine:
    def __init__(self, path):
        """
        Path can be a drive (e.g., /dev/sdb) or a file (for VM safe testing)
        """
        self.path = path

    def single_pass_wipe(self):
        """Overwrite path with random data (works for drive or file)."""
        print(f"[INFO] Starting single-pass wipe on {self.path}...")
        try:
            # Safe mode: if file, overwrite directly
            if os.path.isfile(self.path):
                with open(self.path, "wb") as f:
                    f.write(os.urandom(os.path.getsize(self.path)))
            else:
                cmd = [
                    "sudo", "dd",
                    "if=/dev/urandom",
                    f"of={self.path}",
                    "bs=1M",
                    "status=progress"
                ]
                subprocess.run(cmd, check=True)
            print(f"[SUCCESS] {self.path} wiped successfully.")
        except Exception as e:
            print(f"[ERROR] Wipe failed: {e}")

    def quick_zero_fill(self):
        """Overwrite path with zeros (faster, for testing)."""
        print(f"[INFO] Starting zero-fill on {self.path}...")
        try:
            if os.path.isfile(self.path):
                with open(self.path, "wb") as f:
                    f.write(b"\x00" * os.path.getsize(self.path))
            else:
                cmd = [
                    "sudo", "dd",
                    "if=/dev/zero",
                    f"of={self.path}",
                    "bs=1M",
                    "status=progress"
                ]
                subprocess.run(cmd, check=True)
            print(f"[SUCCESS] Zero-fill completed: {self.path}")
        except Exception as e:
            print(f"[ERROR] Zero-fill failed: {e}")
