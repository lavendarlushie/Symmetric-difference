set1 = {1, 2, 3, 4, 5}
set2 = {3.0, 4.0, 6, 7}
sym_diff_numbers = set1.symmetric_difference(set2)
print("Symmetric Difference (Numbers):", sym_diff_numbers)



set3 = {'a', 'b', 'c', 'd'}
set4 = {'c', 'd', 'e', 'f'}
sym_diff_alphabets = set3.symmetric_difference(set4)
print("Symmetric Difference (Alphabets):", sym_diff_alphabets)



word1 = "python"
word2 = "coding"
set5 = set(word1)
set6 = set(word2)
sym_diff_letters = set5.symmetric_difference(set6)
print("Symmetric Difference (Letters from words):", sym_diff_letters)