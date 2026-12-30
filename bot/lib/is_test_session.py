import sys

is_test_session = any(
    (
        "pytest" in sys.argv[0],
        "unittest" in sys.argv[0],
    )
)

__all__ = ("is_test_session")
