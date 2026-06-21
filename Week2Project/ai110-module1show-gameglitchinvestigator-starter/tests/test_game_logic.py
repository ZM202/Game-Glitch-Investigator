from logic_utils import check_guess, parse_guess


# --- existing tests (fixed to unpack the tuple check_guess returns) ---

def test_winning_guess():
    outcome, message = check_guess(50, 50)
    assert outcome == "Win"

def test_guess_too_high():
    outcome, message = check_guess(60, 50)
    assert outcome == "Too High"

def test_guess_too_low():
    outcome, message = check_guess(40, 50)
    assert outcome == "Too Low"


# --- regression tests for the hint-reversal bug ---
# Bug: check_guess had the direction messages swapped.
# "Too High" was paired with "Go HIGHER!" and "Too Low" with "Go LOWER!" —
# exactly backwards. Players were being told to move further from the answer.

def test_too_high_hint_says_go_lower():
    # Guess 60, secret 50 → player is too high, must guess LOWER
    outcome, message = check_guess(60, 50)
    assert outcome == "Too High"
    assert "LOWER" in message, f"Expected hint to say LOWER, got: {message}"
    assert "HIGHER" not in message, f"Hint must not say HIGHER when guess is too high, got: {message}"

def test_too_low_hint_says_go_higher():
    # Guess 40, secret 50 → player is too low, must guess HIGHER
    outcome, message = check_guess(40, 50)
    assert outcome == "Too Low"
    assert "HIGHER" in message, f"Expected hint to say HIGHER, got: {message}"
    assert "LOWER" not in message, f"Hint must not say LOWER when guess is too low, got: {message}"

def test_alphabetical_trap_numeric_comparison():
    # Regression for the str-cast bug (secret converted to str on even attempts
    # in the original app.py, causing lexicographic comparison).
    # "9" > "50" alphabetically (because "9" > "5"), but 9 < 50 numerically.
    # With the fix, check_guess always receives ints and must return "Too Low".
    outcome, message = check_guess(9, 50)
    assert outcome == "Too Low", (
        f"9 < 50 numerically, so outcome must be 'Too Low', got '{outcome}'. "
        "Alphabetical comparison would wrongly return 'Too High'."
    )
    assert "HIGHER" in message

def test_hint_emoji_matches_direction():
    # The original bug also had swapped emojis: 📈 on Too High, 📉 on Too Low.
    # 📉 (down arrow) should accompany "Too High" (go lower).
    # 📈 (up arrow) should accompany "Too Low" (go higher).
    _, high_message = check_guess(99, 50)
    assert "📉" in high_message, f"Too High hint should have 📉 (down), got: {high_message}"

    _, low_message = check_guess(1, 50)
    assert "📈" in low_message, f"Too Low hint should have 📈 (up), got: {low_message}"

def test_correct_guess_returns_win_message():
    outcome, message = check_guess(50, 50)
    assert outcome == "Win"
    assert "Correct" in message or "🎉" in message


# --- regression tests for the str-cast bug (Bug #1 root cause) ---
# Root cause: app.py cast secret to str on even attempts, so check_guess received
# a string instead of an int. Python then compared lexicographically:
#   "9" > "50" → True (because "9" > "5"), so 9 was wrongly flagged as "Too High".
# Fix: always pass secret as int. These tests guard parse_guess as the last
# integer-guarantee layer before check_guess is called.

def test_parse_guess_always_returns_int():
    # parse_guess must return an int, not a str — the bug relied on a str sneaking in
    ok, value, _ = parse_guess("9")
    assert ok is True
    assert isinstance(value, int), f"Expected int, got {type(value)}"

def test_parse_guess_large_number_is_int():
    ok, value, _ = parse_guess("50")
    assert ok is True
    assert isinstance(value, int)
    assert value == 50

def test_str_cast_would_break_comparison():
    # Demonstrates what the bug did: comparing int guess to str secret.
    # "9" > "50" is True lexicographically, but 9 < 50 numerically.
    # This test is a canary — it will start failing if check_guess ever
    # compares against a string again.
    outcome_correct, _ = check_guess(9, 50)      # correct: int vs int
    assert outcome_correct == "Too Low", (
        "9 < 50 numerically → must be 'Too Low'. "
        "If this fails, check_guess may be doing string comparison again."
    )

import pytest

@pytest.mark.parametrize("guess,secret,expected_outcome", [
    (9,  50, "Too Low"),   # the exact pair the str-cast bug broke
    (51, 50, "Too High"),
    (1,  50, "Too Low"),
    (99, 50, "Too High"),
    (50, 50, "Win"),
])
def test_check_guess_numeric_outcomes(guess, secret, expected_outcome):
    outcome, _ = check_guess(guess, secret)
    assert outcome == expected_outcome, (
        f"check_guess({guess}, {secret}) returned '{outcome}', expected '{expected_outcome}'. "
        "A string-comparison regression would flip the Too High / Too Low cases."
    )
