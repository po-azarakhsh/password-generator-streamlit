from abc import ABC, abstractmethod
import random
import string
from typing import Union, Sequence
import nltk
from nltk.corpus import words



class PasswordGenerator(ABC):
    """Abstract class for generating password
    """

    @abstractmethod
    def generate(self):
        pass


class PinGenerator(PasswordGenerator):
    """Generates a pin inherited from PasswordGenerator.
    """
    def __init__(self, length: int = 8):
        self.length = length

    def generate(self):
        """Generates a pin randomly.

        :return: _description_
        :rtype: _type_
        """
        return ''.join([random.choice(string.digits) for _ in range(self.length)])


class RandomPasswordGenerator(PasswordGenerator):
    """
    A password generator that creates random passwords from a customizable pool of 
    characters including numbers, symbols, lowercase letters, and uppercase letters.

    Parameters
    ----------
    length : Length of the generated password (default is 12).
    include_numbers : Whether to include digits (0–9) in the password (default is True).
    include_symbols : Whether to include symbols (punctuation characters) in the password (default is True).
    include_lowercase : Whether to include lowercase alphabet characters (a–z) in the password (default is True).
    include_uppercase : Whether to include uppercase alphabet characters (A–Z) in the password (default is True).

    Raises
    ------
    ValueError
        If all of ``include_numbers``, ``include_symbols``, ``include_lowercase``, 
        and ``include_uppercase`` are set to False, since at least one character type 
        must be chosen to generate a password.

    """

    def __init__(
            self,
            length: int = 12,
            include_numbers: bool = True,
            include_symbols: bool = True,
            include_lowercase: bool = True,
            include_uppercase: bool = True,
    ):
        
        if not (include_numbers or include_symbols or
            include_lowercase or include_uppercase):
            raise ValueError("At least one type must be selected!")
        
        self.length = length
        self.include_numbers = include_numbers
        self.include_symbols = include_symbols
        self.include_lowercase = include_lowercase
        self.include_uppercase = include_uppercase

    def generate(self) -> str:
        """
        Generate a random password based on the selected options.

        Returns
        -------
        str
            The generated password.
        """

        pool = ''
        if self.include_numbers:
            pool += string.digits
        if self.include_symbols:
            pool += string.punctuation
        if self.include_lowercase:
            pool += string.ascii_lowercase
        if self.include_uppercase:
            pool += string.ascii_uppercase

        pool_list = list(pool)
        random.shuffle(pool_list)
        pool = ''.join(pool_list)
        
        return ''.join([random.choice(pool) for _ in range(self.length)])


class MemorablePasswordGenerator(PasswordGenerator):
    """
    Generate memorable passwords by combining random words.

    Parameters
    ----------
    number_of_words : int, default 4
        Number of words to include in the password.
    separator : str, default '-'
        String used to join the words in the password.
    capitalization : bool, default False
        If True, randomly capitalize some words.
    word_length : int or sequence of int, default 4
        Length(s) of words to use in the password.
        If an int is provided, only words of that length are used.
        If a sequence, words of any of the specified lengths are used.
    words_source : str, default 'file'
        Source of words. Must be either 'nltk' or 'file'.

    Raises
    ------
    TypeError
        If `words_source` is not 'nltk' or 'file'.

    Notes
    -----
    - When using `words_source='file'`, the file 'data/words_freq.txt' must exist.
    - Internally, only the first 100 words of each specified length are used.
    """
        
    def __init__(
            self,
            number_of_words: int = 4,
            separator: str = '-',
            capitalization: bool = False,
            word_length: Union[int, Sequence[int]] = (4, 5, 6, 7, 8),
            words_source: str = 'nltk',
            word_library=None,
    ):
        self.number_of_words = number_of_words
        self.separator = separator
        self.captilaziation = capitalization
        self.words_source = words_source
        self.word_library = word_library
    
        if isinstance(word_length, int):
            self.word_length = (word_length,)
        else:
            self.word_length = tuple(word_length)


    def generate(self):
        """
        Generate a memorable password by combining random words.

        Returns
        -------
        str
            The generated password.
        """

        words = self.words_list()
        words_list = []
        for _ in range(self.number_of_words):
            selected_word = random.choice(words[random.choice(self.word_length)])
            if self.captilaziation:
                if random.choice([True, False]):
                    selected_word = selected_word.upper()
            words_list.append(selected_word)
        return f'{self.separator}'.join(words_list)

    def words_list(self):
        """
        Build a dictionary of words grouped by length.

        Returns
        -------
        dict[int, list[str]]
            Keys are word lengths, values are lists of words of that length.
        """
        words_dict = {i: [] for i in self.word_length}
        if self.words_source == 'nltk':
            for length in self.word_length:
                while len(words_dict[length]) <= 50:
                    for w in words.words():
                        if len(w) == length:
                            words_dict[length].append(w)

        elif self.words_source == 'file':
            # with open('src/data/words.txt', 'r') as f:
            for line in self.word_library:
                word = line.decode("utf-8").rstrip()
                for length in self.word_length:
                    if len(words_dict[length]) >= 50:
                        break                      
                    if len(word) == length:
                        words_dict[length].append(word)
        else:
            raise TypeError("One source for words must be selected from 'nltk' or 'file'")
        return words_dict
    

def test_pin_generator():
    pin_gen = PinGenerator(length=6)
    pin_code = pin_gen.generate()
    print(pin_code)
    assert len(pin_code) == 6
    assert all(char in string.digits for char in pin_code)


def test_random_password_generator():
    random_password_generator = RandomPasswordGenerator(
        length=10,
        include_numbers=True,
        include_symbols=True,
        include_lowercase=True,
        include_uppercase=True,
    )
    password = random_password_generator.generate()
    print(password)
    assert len(password) == 10
    assert any(char in string.digits for char in password)
    assert any(char in string.punctuation for char in password)
    assert any(char in string.ascii_lowercase for char in password)
    assert any(char in string.ascii_uppercase for char in password)


def test_memorable_password_generator():
    memorable_password = MemorablePasswordGenerator(
        number_of_words=6,
        separator='-',
        capitalization=True,
        word_length=(4, 5, 6),
        words_source='nltk'
    )
    password = memorable_password.generate()
    print(password)
    assert len(password.split('-')) == 6


def main():
    print("Testing RandomPasswordGenerator:")
    test_random_password_generator()
    print()
    print("Testing MemorablePasswordGenerator:")
    test_memorable_password_generator()
    print()
    print("Testing PinCodeGenerator:")
    test_pin_generator()



if __name__ == '__main__':
    main()
