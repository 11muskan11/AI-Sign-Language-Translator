class SentenceBuilder:
    def __init__(self):
        self.sentence =[]

    def add_word(self,word):
        word = word.strip()

        if word !="":
            self.sentence.append(word)

    def get_sentence(self):
        return " ".join(self.sentence)

    def clear(self):
        self.sentence=[]