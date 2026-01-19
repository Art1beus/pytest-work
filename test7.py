def test_count_vowels_basic():
    assert count_vowels("Привет") == 2 
    assert count_vowels("Hello") == 2
    assert count_vowels("Sky") == 0
    assert count_vowels("АЕЁИОУЫЭЮЯ") == 10
    assert count_vowels("aeiou") == 5