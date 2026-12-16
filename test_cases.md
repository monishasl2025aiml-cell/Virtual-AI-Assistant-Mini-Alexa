# Virtual AI Assistant - Testing Documentation

## Testing Overview

- Project: Virtual AI Assistant (Mini Alexa)
- Developer: Monisha SL
- Testing Type: Manual Functional Testing
- Environment: Python 3 and VS Code

## Test Cases

| ID | Test Input | Expected Output | Status |
|---|---|---|---|
| TC-01 | Enter user name | Personalized welcome | Passed |
| TC-02 | hello | Personalized greeting | Passed |
| TC-03 | date | Current date | Passed |
| TC-04 | time | Current time | Passed |
| TC-05 | calculate 10 + 5 | 15 | Passed |
| TC-06 | calculate 20 - 5 | 15 | Passed |
| TC-07 | calculate 5 * 6 | 30 | Passed |
| TC-08 | calculate 100 / 5 | 20 | Passed |
| TC-09 | calculate 5 / 0 | Division by zero error message | Passed |
| TC-10 | calculate apple + 5 | Invalid input message | Passed |
| TC-11 | calculate 10 % 3 | Invalid operator message | Passed |
| TC-12 | calculate 10 | Invalid format message | Passed |
| TC-13 | quote (repeat 5 times) | At least two different quotes | Passed |
| TC-14 | joke (repeat 5 times) | At least two different jokes | Passed |
| TC-15 | fact (repeat 5 times) | At least two different facts | Passed |
| TC-16 | game | Starts guessing game | Passed |
| TC-17 | Invalid game input | Friendly error message | Passed |
| TC-18 | Out-of-range guess | Range warning | Passed |
| TC-19 | Correct guess | Congratulations message | Passed |
| TC-20 | Five incorrect guesses | Game over message | Passed |
| TC-21 | recommend | Time-based activity recommendation | Passed |
| TC-22 | perceptron: 2, 3, 1 | Output 1 | Passed |
| TC-23 | perceptron: 0, 0, 0 | Output 0 | Passed |
| TC-24 | Invalid perceptron input | Invalid input message | Passed |
| TC-25 | xyz | Friendly fallback response | Passed |
| TC-26 | help | List of available commands | Passed |
| TC-27 | exit | Graceful program termination | Passed |

## Testing Summary

- Total Test Cases: 27
- Passed: To be updated
- Failed: To be updated

## Conclusion

Testing verifies functional correctness, command recognition,
error handling, reliability and AI concept demonstrations.
