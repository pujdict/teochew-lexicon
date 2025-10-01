import zhconv
import csv
import re


def is_cjk_character(char, basic_only=False) -> bool:
    # CJK Unified Ideographs                  4E00-9FFF   Common
    # CJK Unified Ideographs Extension A      3400-4DBF   Rare
    # CJK Unified Ideographs Extension B      20000-2A6DF Rare, historic
    # CJK Unified Ideographs Extension C      2A700–2B73F Rare, historic
    # CJK Unified Ideographs Extension D      2B740–2B81F Uncommon, some in current use
    # CJK Unified Ideographs Extension E      2B820–2CEAF Rare, historic
    # CJK Unified Ideographs Extension F      2CEB0–2EBEF  Rare, historic
    # CJK Unified Ideographs Extension G      30000–3134F  Rare, historic
    # CJK Unified Ideographs Extension H      31350–323AF Rare, historic
    # CJK Compatibility Ideographs            F900-FAFF   Duplicates, unifiable variants, corporate characters
    # CJK Compatibility Ideographs Supplement 2F800-2FA1F Unifiable variants
    # CJK Radicals / Kangxi Radicals          2F00–2FDF
    # CJK Radicals Supplement                 2E80–2EFF
    # CJK Symbols and Punctuation             3000–303F
    for c in char:
        o = ord(c)
        if basic_only:
            return 0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF
        return (
                0x4E00 <= o <= 0x9FFF or
                0x3400 <= o <= 0x4DBF or
                0x20000 <= o <= 0x2A6DF or
                0x2A700 <= o <= 0x2B73F or
                0x2B820 <= o <= 0x2CEAF or
                0x2CEB0 <= o <= 0x2EBEF or
                0x30000 <= o <= 0x3134F or
                0x31350 <= o <= 0x323AF or
                0xF900 <= o <= 0xFAFF or
                0x2F800 <= o <= 0x2FA1F or
                0x2F00 <= o <= 0x2FDF or
                0x2E80 <= o <= 0x2EFF or
                0x3000 <= o <= 0x303F
        )
    return False


with open('phrase.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    rows = list(reader)
    header = rows[0]
    rows = rows[1:]


new_rows = [header]


def unify_phrase_simple_puj(s: str):
    s = s.replace('chh', 'tsh')
    s = s.replace('ch', 'ts')
    s = s.replace('z', 'j')
    s = s.replace('ienn', 'ionn')
    s = s.replace('ieh', 'ioh')
    s = re.sub(r'ie(\d)', r'io\1', s)
    s = re.sub(r'ien(\d)', r'ian\1', s)
    s = re.sub(r'iet(\d)', r'iat\1', s)
    return s



for row in rows:
    phrase: str = row[0]
    phrase_char_list = []
    cur_chars = ''
    # split the phrase with '-' '--' ' '
    for char in phrase:
        if char == '-' or char == ' ' or is_cjk_character(char):
            if cur_chars:
                phrase_char_list.append('＊')
            if is_cjk_character(char):
                phrase_char_list.append(char)
            cur_chars = ''
        else:
            cur_chars += char
    if cur_chars:
        phrase_char_list.append('＊')
    phrase_simple_puj: str = row[1]
    phrase_simple_puj = unify_phrase_simple_puj(phrase_simple_puj)
    phrase_simple_puj_list = []
    simple_puj_regexp = r'\w+'
    for match in re.finditer(simple_puj_regexp, phrase_simple_puj):
        phrase_simple_puj_list.append(match.group())
    if len(phrase_char_list) != len(phrase_simple_puj_list):
        print(phrase)
        continue
    # phrase_char_list = [zhconv.convert(x, 'zh-cn') if is_cjk_character(x) else x
    #                     for x in phrase_char_list]
    phrase_new = ''.join(phrase_char_list)
    new_row = [phrase_new, phrase_simple_puj, *row[2:]]
    new_rows.append(new_row)


with open('phrase.csv', 'w', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(new_rows)


if __name__ == '__main__': pass
