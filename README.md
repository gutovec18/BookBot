# BookBot

BookBot is a command-line tool that reads a book from a text file and prints a short report: how many words it has and how often each letter appears.

It's my first project on the Boot.dev backend path. I used it to practice reading files, working with strings and dictionaries, sorting data and handling command-line arguments.

## Usage

You need Python 3.9 or newer. There is nothing to install.

```bash
python3 main.py books/frankenstein.txt
```

Example output, shortened:

```text
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
o: 24494
i: 23927
...
============= END ===============
```

To analyze your own book, pass the path to any UTF-8 `.txt` file.

## How it works

1. Reads the whole file into memory.
2. Splits the text on whitespace to count the words.
3. Converts the text to lowercase and counts every character in a dictionary.
4. Sorts the characters from most to least common and prints only the letters. Accented letters such as `é` or `ř` are counted separately.

| File | What it does |
|---|---|
| `main.py` | Reads the file path from the command line and prints the report |
| `stats.py` | Reads the book, counts words and characters, and sorts the results |
| `books/` | Three sample books to try |

## Sample books

| Book | Words counted |
|---|---|
| *Frankenstein* | 75,767 |
| *Moby Dick* | 215,838 |
| *Pride and Prejudice* | 130,410 |

The books come from [Project Gutenberg](https://www.gutenberg.org). The counts include the header and license text that Project Gutenberg adds to each file.
