
import unittest

# Discover all test files inside tests folder
test_loader = unittest.TestLoader()

test_suite = test_loader.discover(
    start_dir="tests",
    pattern="test_*.py"
)

# Run all discovered tests
test_runner = unittest.TextTestRunner(verbosity=2)

print("\n========== INSURE DATA PIPELINE TESTS ==========")

result = test_runner.run(test_suite)

# Display final result
print("\n========== TEST SUMMARY ==========")
print("Tests run:", result.testsRun)
print("Failures:", len(result.failures))
print("Errors:", len(result.errors))

if result.wasSuccessful():
    print("\nALL AUTOMATED TESTS PASSED")
else:
    print("\nSOME TESTS FAILED")
