# PySword from https://github.com/wasdin/SWORD-to-JSON
from pysword.modules import SwordModules
import argparse, json, sys

# Windows: python sword_to_json_mini.py --source_file swordmod\SpaPlatense.zip --bible_version SpaPlatense --output_file swordmod\SpaPlatense.json
# Linux: python sword_to_json_mini.py --source_file ./swordmod/SpaPlatense.zip --bible_version SpaPlatense --output_file ./swordmod/SpaPlatense.json

# To install and use psyword on a new Linux system:
# sudo apt install python3-full python3-venv
# python3 -m venv ~/venvs/python
# source ~/venvs/python/bin/activate
# pip install pysword
# pip install future

if sys.version_info > (3, 0):
    from past.builtins import xrange
print("Hello!")

def generate_dict(source_file, bible_version):
    modules = SwordModules(source_file)
    found_modules = modules.parse_modules()
    bible = modules.get_bible_from_module(bible_version)

    books = bible.get_structure()._books['ot'] + bible.get_structure()._books['nt']

    bib = {}
    bib['books'] = []

    for book in books:
        chapters = []
        for chapter in xrange(1, book.num_chapters+1):
            verses = []
            for verse in xrange(1, len(book.get_indicies(chapter))+1 ):
                verses.append({
                    'verse': verse,
                    'chapter': chapter,
                    'name': book.name + " " + str(chapter) + ":" + str(verse),
                    'text': bible.get(books=[book.name], chapters=[chapter], verses=[verse])
                    })
            chapters.append({
                'chapter': chapter,
                'name': book.name + " " + str(chapter),
                'verses': verses
            })
        bib['books'].append({
            'name': book.name,
            'chapters': chapters
        })
    
    return bib

def cleanup_json(data):
    new_data = {"books": []}

    for book in data['books']:
        new_book = {"name": book["name"], "chapters": []}
        for chapter in book["chapters"]:
            new_chapter = []
            for verse in chapter["verses"]:
                if verse["text"]:
                    new_chapter.append(verse["text"].rstrip())
                else:
                    print("Empty verse at", verse["name"])
            new_book["chapters"].append(new_chapter)
        new_data["books"].append(new_book)  
    return new_data 

def write_json(bible_dict, output_file):
    with open(output_file, 'w', encoding='utf-8') as outfile:  
        json.dump(bible_dict, outfile, ensure_ascii=False, indent=4)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source_file')
    parser.add_argument('--bible_version')
    parser.add_argument('--output_file')
    args = parser.parse_args()

    bible_dict = generate_dict(args.source_file, args.bible_version)
    print("Cleaning...")
    bible_dict = cleanup_json(bible_dict)
    write_json(bible_dict, args.output_file)
    print("Done!")

if __name__ == "__main__": main()
