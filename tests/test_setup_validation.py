"""
Validation tests to verify the testing infrastructure setup works correctly.
These tests ensure that pytest, coverage, fixtures, and configuration are working.
"""

import pytest
import sys
import os
from pathlib import Path


class TestSetupValidation:
    """Test class to validate the testing infrastructure setup."""
    
    def test_pytest_is_working(self):
        """Verify that pytest is running correctly."""
        assert True, "pytest is working!"
    
    def test_python_version(self):
        """Verify Python version compatibility."""
        assert sys.version_info >= (3, 8), f"Python version {sys.version_info} is not supported"
    
    def test_project_structure_exists(self):
        """Verify the basic project structure exists."""
        project_root = Path(__file__).parent.parent
        assert project_root.exists(), "Project root should exist"
        assert (project_root / "scripts").exists(), "Scripts directory should exist"
        assert (project_root / "pyproject.toml").exists(), "pyproject.toml should exist"
    
    def test_fixtures_are_available(self, temp_dir, temp_file):
        """Test that common fixtures from conftest.py work."""
        assert temp_dir.exists(), "temp_dir fixture should create a directory"
        assert temp_file.exists(), "temp_file fixture should create a file"
        
        # Test writing to temp directory
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.read_text() == "test content"
    
    def test_mock_fixtures_work(self, mock_torch, mock_gc):
        """Test that mock fixtures are properly configured."""
        assert mock_torch is not None, "mock_torch fixture should be available"
        assert mock_gc is not None, "mock_gc fixture should be available"
        
        # Test that mocks can be called
        mock_torch.cuda.empty_cache()
        mock_torch.cuda.empty_cache.assert_called_once()
        
        mock_gc()
        mock_gc.assert_called_once()
    
    def test_sample_config_fixture(self, sample_config):
        """Test that configuration fixture works."""
        assert isinstance(sample_config, dict), "sample_config should be a dictionary"
        assert 'debug' in sample_config, "sample_config should contain 'debug' key"
        assert 'memory_threshold' in sample_config, "sample_config should contain 'memory_threshold' key"
    
    @pytest.mark.unit
    def test_unit_marker_works(self):
        """Test that custom pytest markers work."""
        assert True, "Unit marker is working"
    
    @pytest.mark.integration
    def test_integration_marker_works(self):
        """Test that integration marker works."""
        assert True, "Integration marker is working"
    
    def test_environment_reset_fixture(self):
        """Test that environment variables are properly managed."""
        original_env = dict(os.environ)
        os.environ['TEST_VAR'] = 'test_value'
        assert os.environ.get('TEST_VAR') == 'test_value'
        # The reset_environment fixture should clean this up after the test


class TestCoverageValidation:
    """Test class to validate coverage reporting works."""
    
    def test_coverage_reporting_setup(self):
        """Test that validates we can measure code coverage."""
        # This test exists primarily to be covered by coverage reporting
        def dummy_function():
            return "covered"
        
        result = dummy_function()
        assert result == "covered", "Coverage should measure this function call"
    
    def test_uncovered_branch(self):
        """Test with conditional logic for coverage branch testing."""
        test_condition = True
        if test_condition:
            covered_branch = "this should be covered"
        else:
            uncovered_branch = "this should not be covered"  # pragma: no cover
        
        assert test_condition is True


def test_module_level_function():
    """Module-level test function to ensure pytest discovers all test types."""
    assert 1 + 1 == 2, "Basic arithmetic should work"


@pytest.mark.parametrize("input_value,expected", [
    (1, 1),
    (2, 4),
    (3, 9),
    (4, 16),
])
def test_parametrized_tests_work(input_value, expected):
    """Test that pytest parametrization works correctly."""
    assert input_value ** 2 == expected