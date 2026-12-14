def get_book_text(path_to_file: str) -> str:
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents

def word_count(file_contents: str) -> int:
    words = file_contents.split()
    num_words: int = 0
    for i in words:
        num_words += 1

    return num_words

def char_count(book_text: str) -> dict[str, int]:
    dict_count = {}
    book_text_lower = book_text.lower()

    for i in book_text_lower:
        for a in i:
            if a in dict_count:
                dict_count[a] += 1
            else:
                dict_count[a] = 1

    return dict_count

def sort_on(dict_tuple: tuple[str, int]) -> int:
    return dict_tuple[1]

def chars_dict_to_sorted_list(dict_count: dict[str, int]) -> list[tuple[str, int]]:
    sort_htL: list[tuple[str, int]] = []

    for i in dict_count:
        count_touple = (i, dict_count[i])
        sort_htL.append(count_touple)

    sorted_list = sorted(sort_htL, reverse=True, key=sort_on)

    return sorted_list
