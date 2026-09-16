"""Import shim so client-session.py can reuse detect_timezone from session-context.py."""
import importlib.util, os
_spec = importlib.util.spec_from_file_location("_sc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "session-context.py"))
_mod = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mod)
detect_timezone = _mod.detect_timezone
