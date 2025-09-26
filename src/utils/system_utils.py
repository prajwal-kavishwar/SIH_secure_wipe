import subprocess
import os

class SystemUtils:

    @staticmethod
    def run_cmd(cmd_list):
        """Run a shell command safely and return output"""
        try:
            result = subprocess.check_output(cmd_list, stderr=subprocess.STDOUT)
            return result.decode().strip()
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Command failed: {e.output.decode().strip()}")
            return None

    @staticmethod
    def mount_drive(drive_path, mount_point):
        """Mount a drive to a given mount point"""
        if not os.path.exists(mount_point):
            os.makedirs(mount_point)
        cmd = ["sudo", "mount", drive_path, mount_point]
        return SystemUtils.run_cmd(cmd)

    @staticmethod
    def unmount_drive(mount_point):
        """Unmount a mounted drive"""
        cmd = ["sudo", "umount", mount_point]
        return SystemUtils.run_cmd(cmd)

    @staticmethod
    def is_mounted(mount_point):
        """Check if a path is currently mounted"""
        with open("/proc/mounts", "r") as f:
            mounts = f.read()
        return mount_point in mounts
