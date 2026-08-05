import time

class WordBuilder:
    def __init__(self):
        self.current_word = ""
        self.last_prediction = ""
        self.last_time = time.time()
        self.cooldown =1.0

    def update(self, prediction):

        current_time = time.time()
        if prediction == "":
            return self.current_word

        if prediction == "nothing":
            return self.current_word

        if prediction == self.last_prediction:
            return self.current_word

        if current_time - self.last_time < self.cooldown:
            return self.current_word

        self.last_prediction= prediction
        self.last_time = current_time

        if prediction =="del":
            self.current_word=self.current_word[:-1]

        elif prediction=="space":
            self.current_word+=" "
        else:
            self.current_word +=prediction

        return self.current_word

    def clear(self):
        self.current_word=""
        self.last_prediction=""
        self.last_time = time.time()

    def get_word(self):
        return self.current_word