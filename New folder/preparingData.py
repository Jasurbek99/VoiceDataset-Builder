from collection import Counter
def soz_sany(text):
    return Counter(text.split())

def delete_return_word(text):
    sozler = soz_sany(text)
    new_text = []
    for soz in text.split():
        if sozler[soz] <= 3:
            new_text.append(soz)
    return ' '.join(new_text)


def clean_data(first_file, last_file):
    with open (first_file, 'r' , encoding='utf-8') as file:
        data = file.read()
        clean__data = delete_return_word(data)
    with open (last_file, 'w' , encoding ='utf-8') as file:
        file.write(clean__data)



first_file = "first_file.txt"     
last_file ="last_file.txt"
clean_data(first_file, last_file)
