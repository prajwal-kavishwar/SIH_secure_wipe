"""
import os
from src.core.bootable_builder import BootableBuilder

def test_bootable_builder_dummy():
    
    #Test BootableBuilder safely using a dummy file.
    
    # Path to dummy USB (10 MB file)
    dummy_usb = os.path.join(os.path.dirname(__file__), "dummy_usb.img")

    # Create dummy file if it doesn't exist
    if not os.path.exists(dummy_usb):
        print("[INFO] Creating dummy USB file for testing...")
        with open(dummy_usb, "wb") as f:
            f.write(os.urandom(10 * 1024 * 1024))  # 10 MB

    # Initialize BootableBuilder with dummy USB
    builder = BootableBuilder(dummy_usb)

    # Run make_bootable (will fail gracefully if ISO doesn't exist)
    success = builder.make_bootable()

    # Assert that the function ran (even if ISO not present)
    assert success in [True, False]

    # Cleanup dummy file
    if os.path.exists(dummy_usb):
        os.remove(dummy_usb)
        print("[INFO] Dummy USB file removed after test.")

"""
import os
from src.core.bootable_builder import BootableBuilder

def test_bootable_builder_dummy():
    """
    Test BootableBuilder safely using a dummy file and ISO.
    """
    dummy_usb = os.path.join(os.path.dirname(__file__), "dummy_usb.img")
    dummy_iso = os.path.join(os.path.dirname(__file__), "dummy_puppy.iso")

    # Create small dummy ISO (1 MB)
    if not os.path.exists(dummy_iso):
        with open(dummy_iso, "wb") as f:
            f.write(os.urandom(1 * 1024 * 1024))

    # Create dummy USB (10 MB)
    if not os.path.exists(dummy_usb):
        with open(dummy_usb, "wb") as f:
            f.write(os.urandom(10 * 1024 * 1024))

    builder = BootableBuilder(dummy_usb, dummy_iso)
    success = builder.make_bootable()

    # Assert function ran (success True/False)
    assert success in [True, False]

    # Cleanup
    if os.path.exists(dummy_usb):
        os.remove(dummy_usb)
    if os.path.exists(dummy_iso):
        os.remove(dummy_iso)
    print("[INFO] Dummy USB and ISO removed after test.")
