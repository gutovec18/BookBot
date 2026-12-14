from stats import get_book_text, word_count, char_count, chars_dict_to_sorted_list
import sys

def print_report(book_path: str, word_count: int, sorted_list: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for i in sorted_list:
        if i[0].isalpha():
             print(f"{i[0]}: {i[1]}")

    print("============= END ===============")

def main ():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path = sys.argv[1]
    text = get_book_text(path)
    count = word_count(text)
    chars = char_count(text)
    sort = chars_dict_to_sorted_list(chars)

    print_report(path, count, sort)

main()