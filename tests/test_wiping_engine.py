import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from core.wipe_engine import WipeEngine

def test_file_wipe():
    """
    Test wiping a dummy file safely (zero-fill).
    """
    # Create a dummy file (10 MB)
    test_file = os.path.join(os.path.dirname(__file__), "dummy_test_file.bin")
    with open(test_file, "wb") as f:
        f.write(b"\x00" * 10 * 1024 * 1024)

    we = WipeEngine(test_file)
    
    # Run zero-fill (safe test)
    we.quick_zero_fill()

    # Check file still exists after wipe (overwrite doesn't delete file)
    assert os.path.exists(test_file)

    # Cleanup
    os.remove(test_file)
    print("[INFO] Test completed and dummy file removed.")
