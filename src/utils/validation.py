import os

class Validation:

    @staticmethod
    def is_valid_drive(drive_path):
        """Check if the drive exists and is a block device"""
        return os.path.exists(drive_path) and os.path.exists(f"/sys/block/{os.path.basename(drive_path)}")

    @staticmethod
    def is_safe_to_wipe(drive_info):
        """Ensure system drive is not wiped"""
        if drive_info.get("system_drive"):
            print(f"[WARNING] {drive_info['path']} is system drive — skipping!")
            return False
        return True
