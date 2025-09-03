import pytest
import tempfile
import os
from pathlib import Path
from unittest.mock import MagicMock, patch


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def temp_file():
    """Create a temporary file for tests."""
    with tempfile.NamedTemporaryFile(mode='w+', delete=False) as f:
        temp_path = Path(f.name)
        yield temp_path
        if temp_path.exists():
            temp_path.unlink()


@pytest.fixture
def mock_torch():
    """Mock torch module for tests that don't need actual torch functionality."""
    with patch('torch.cuda.empty_cache') as mock_empty_cache, \
         patch('torch.cuda.ipc_collect') as mock_ipc_collect:
        mock_torch = MagicMock()
        mock_torch.cuda.empty_cache = mock_empty_cache
        mock_torch.cuda.ipc_collect = mock_ipc_collect
        yield mock_torch


@pytest.fixture
def mock_gc():
    """Mock gc module for garbage collection tests."""
    with patch('gc.collect') as mock_collect:
        yield mock_collect


@pytest.fixture
def mock_gradio_components():
    """Mock Gradio components for UI tests."""
    with patch('gradio.Accordion') as mock_accordion, \
         patch('gradio.Button') as mock_button:
        yield {
            'accordion': mock_accordion,
            'button': mock_button
        }


@pytest.fixture
def mock_modules_shared():
    """Mock modules.shared for testing script functionality."""
    mock_opts = MagicMock()
    mock_opts.memre_debug = False
    
    with patch('modules.shared.opts', mock_opts) as mock_shared_opts, \
         patch('modules.shared.OptionInfo') as mock_option_info:
        yield {
            'opts': mock_shared_opts,
            'OptionInfo': mock_option_info
        }


@pytest.fixture
def mock_soft_empty_cache():
    """Mock the soft_empty_cache function from different backends."""
    with patch('backend.memory_management.soft_empty_cache') as mock_backend, \
         patch('ldm_patched.modules.model_management.soft_empty_cache') as mock_ldm:
        # By default, backend import succeeds
        yield mock_backend


@pytest.fixture
def capture_output():
    """Fixture to capture stdout/stderr output during tests."""
    from io import StringIO
    import sys
    
    old_stdout = sys.stdout
    old_stderr = sys.stderr
    stdout_capture = StringIO()
    stderr_capture = StringIO()
    
    sys.stdout = stdout_capture
    sys.stderr = stderr_capture
    
    yield {
        'stdout': stdout_capture,
        'stderr': stderr_capture
    }
    
    sys.stdout = old_stdout
    sys.stderr = old_stderr


@pytest.fixture
def sample_config():
    """Provide sample configuration data for tests."""
    return {
        'debug': False,
        'memory_threshold': 0.8,
        'auto_release': True
    }


@pytest.fixture(autouse=True)
def reset_environment():
    """Reset environment variables before each test."""
    original_env = os.environ.copy()
    yield
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture
def mock_display_error():
    """Mock the error display function from modules.errors."""
    with patch('modules.errors.display') as mock_display:
        yield mock_display