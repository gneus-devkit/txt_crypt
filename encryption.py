import string
 
def _shift_translate(text, chars, shift, reverse=False):
    """Translate text by shifting the characters in `chars` circularly."""
    shifted = chars[shift:] + chars[:shift]
    if reverse:
        translation_table = str.maketrans(shifted, chars)
    else:
        translation_table = str.maketrans(chars, shifted)
    return text.translate(translation_table)


def _substitution_translate(text, src_chars, dst_chars):
    """Translate text by substituting each character from src_chars to dst_chars."""
    translation_table = str.maketrans(src_chars, dst_chars)
    return text.translate(translation_table)


def _build_cipher_alphabet(key, fallback=None):
    """Build a unique substitution alphabet from a custom key and fallback characters."""
    if fallback is None:
        fallback = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation + " "
    return "".join(dict.fromkeys(key + fallback))


def encrypt_1(string):
    """1-Step simple caeser cypher encryption"""
    alphabet = 'abcdefghijklmnopqrstuvwxyz '
    return _shift_translate(string, alphabet, 1)


def encrypt_2(string):
    """2-Step simple alphanumeric caesar cypher and simple caeser cyper encryption"""
    alphanumeric = 'abcdefghijklmnopqrstuvwxyz123456789 '
    encrypted_text = _shift_translate(string, alphanumeric, 19)
    return encrypt_1(encrypted_text)


def encrypt_3(string):
    """3-Step random encryption, alphanumeric caesar cypher, and simple caeser cyper encryption"""
    key = "JDSHFKJASDJF;l;sa dflkjas;ldfk;ldsfA:DSLW_#*@)$%($#@TP$##LR:#$943798543805989-3-24:::DSAFSAD)"
    chars = _build_cipher_alphabet(key)
    encrypted_text = _shift_translate(string, chars, 3)
    return encrypt_2(encrypted_text)


def encrypt_4(string):
    """4-Step double random encryption, alphanumeric caesar cypher, and simple caeser cyper encryption"""
    key = "kdjsoasdjfp-=aldmf+_jjde<lsl>ASDhf324aksdfAS]Dkflh ksaj[dfSAADl(98hkdsjf/ASDLKFh32ga'sdhgknf23dlhh:V{L:llkdsk;} "
    chars = _build_cipher_alphabet(key)
    encrypted_text = _shift_translate(string, chars, 18)
    return encrypt_3(encrypted_text)


def encrypt_5(string):
    """5-Step reverse qwerty encryption, double random encryption, alphanumeric caesar cypher, and simple caeser cyper encryption"""
    char = "/.,mnbvcxz';lkjhgfdsa\\][poiuytrewq=-0987654321`?><MNBVCXZ\":LKJHGFDSA|}{POIUYTREWQ+_)(*&^%$#@!~ "
    encrypted_text = _shift_translate(string, char, 14)
    return encrypt_4(encrypted_text)


def encrypt_6(string):
    """6-Step qwerty encryption, reverse qwerty encryption, double random encryption, alphanumeric caesar cypher, and simple caeser cyper encryption"""
    char = " `1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./~!@#$%^&*()_+QWERTYUIOP{}|ASDFGHJKL:\"ZXCVBNM<>?"
    encrypted_text = _shift_translate(string, char, 37)
    return encrypt_5(encrypted_text)


def encrypt_7(string):
    """(7-Step) heavy caeser encryption, qwerty encryption, reverse qwerty encryption, double random encryption, alphanumeric caesar cypher, and simple caeser cyper encryption"""
    char = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890,./!@#$%^&*()_+-=;:[]{}~'`<>\\?\"| "
    encrypted_text = _shift_translate(string, char, 16)
    return encrypt_6(encrypted_text)

def decrypt_1(encrypted_text):
    alphabet = 'abcdefghijklmnopqrstuvwxyz '
    return _shift_translate(encrypted_text, alphabet, 1, reverse=True)

def decrypt_2(encrypted_text):
    alphanumeric = 'abcdefghijklmnopqrstuvwxyz123456789 '
    decoded = decrypt_1(encrypted_text)
    return _shift_translate(decoded, alphanumeric, 19, reverse=True)

def decrypt_3(encrypted_text):
    decoded = decrypt_2(encrypted_text)
    key = "JDSHFKJASDJF;l;sa dflkjas;ldfk;ldsfA:DSLW_#*@)$%($#@TP$##LR:#$943798543805989-3-24:::DSAFSAD)"
    chars = _build_cipher_alphabet(key)
    return _shift_translate(decoded, chars, 3, reverse=True)


def decrypt_4(encrypted_text):
    decoded = decrypt_3(encrypted_text)
    key = "kdjsoasdjfp-=aldmf+_jjde<lsl>ASDhf324aksdfAS]Dkflh ksaj[dfSAADl(98hkdsjf/ASDLKFh32ga'sdhgknf23dlhh:V{L:llkdsk;} "
    chars = _build_cipher_alphabet(key)
    return _shift_translate(decoded, chars, 18, reverse=True)

def decrypt_5(encrypted_text):
    char = "/.,mnbvcxz';lkjhgfdsa\\][poiuytrewq=-0987654321`?><MNBVCXZ\":LKJHGFDSA|}{POIUYTREWQ+_)(*&^%$#@!~ "
    decoded = decrypt_4(encrypted_text)
    return _shift_translate(decoded, char, 14, reverse=True)

def decrypt_6(encrypted_text):
    char = " `1234567890-=qwertyuiop[]\\asdfghjkl;'zxcvbnm,./~!@#$%^&*()_+QWERTYUIOP{}|ASDFGHJKL:\"ZXCVBNM<>?"
    decoded = decrypt_5(encrypted_text)
    return _shift_translate(decoded, char, 37, reverse=True)

def decrypt_7(encrypted_text):
    char = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890,./!@#$%^&*()_+-=;:[]{}~'`<>\\?\"| "
    decoded = decrypt_6(encrypted_text)
    return _shift_translate(decoded, char, 16, reverse=True)

if __name__ == "__main__":
    demo_string = "I really hope that this cypher works. If it works I'm going to create a ton of other different cyphers. After that; 1) I'm going to run this cypher first; 2) Then I'm going to run a different cypher; 3) Next im going to run a 7 stage encryption that runs 7 different encryptions consecutively. The end result will be highly encrypted data."
    
    encrypted = encrypt_7(demo_string)
    print("Encrypted:\n", encrypted)
    decrypted = decrypt_7(encrypted)
    print("\nDecrypted:\n", decrypted)


    
# txt_crypt
