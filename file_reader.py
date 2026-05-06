from pathlib import Path

path = Path("/mnt/d/Programming projects/Study Python and Linux/pcc_3e_main/chapter_10/reading_from_a_file/pi_million_digits.txt")

contents = path.read_text()
print(contents[:1000])