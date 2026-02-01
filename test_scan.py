import sys
from pathlib import Path


def test_scan_script_exists():
    """Test that scan.py exists."""
    here = Path(__file__).resolve().parent
    assert (here / 'scan.py').exists()


if __name__ == '__main__':
    test_scan_script_exists()
    print("test passed")
