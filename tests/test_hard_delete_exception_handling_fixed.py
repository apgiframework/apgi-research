"""
Test to verify the fix for test_hard_delete_exception_handling.
"""

import os
import sys
from unittest.mock import patch

import pytest

# Add parent directory to the path to import the module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.apgi_compliance import ComplianceManager


class TestHardDeleteExceptionHandlingFixed:
    """Test to verify the fix for hard delete exception handling."""

    def setup_method(self):
        """Set up test fixtures."""
        self.manager = ComplianceManager()

    def test_hard_delete_exception_handling_fixed(self):
        """Test hard delete exception handling (lines 165-167) - FIXED VERSION."""
        record = {
            "id": "test_record",
            "data": "test data",
            "created_at": "2023-01-01T00:00:00Z",
        }

        # Mock glob to return file paths
        with patch("glob.glob") as mock_glob:
            mock_glob.return_value = ["/nonexistent/file.txt"]

            # Mock os.remove to raise an exception
            with patch("os.remove", side_effect=OSError("Permission denied")):
                # An incomplete deletion fails closed and is still audited.
                with pytest.raises(OSError, match="hard deletion incomplete"):
                    self.manager._execute_deletion(record, "hard_delete")

                entries = [
                    e
                    for e in self.manager.audit_trail
                    if e.get("action") == "hard_delete"
                    and e.get("record_id") == record["id"]
                ]
                assert entries, "hard_delete should be audited"
                errors = entries[-1].get("details", {}).get("deletion_errors", [])
                assert errors, "Exception should have been handled in audit trail"
                assert "Permission denied" in errors[0]["error"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
