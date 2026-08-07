import time
class WordBuilder:

    def __init__(self):
        self.current_word = ""
        self.last_prediction = ""
        self.last_added_time = 0
        self.cooldown = 1.0  # seconds

    def update(self, prediction):

        current_time = time.time()

        if prediction == "":
            return self.current_word

        if prediction == "nothing":
            self.last_prediction = ""
            return self.current_word

        # Same letter
        if prediction == self.last_prediction:

            # Allow same letter again after cooldown
            if current_time - self.last_added_time >= self.cooldown:
                self.current_word += prediction
                self.last_added_time = current_time

            return self.current_word

        # New prediction
        self.current_word += prediction
        self.last_prediction = prediction
        self.last_added_time = current_time

        return self.current_word

    def clear(self):
        self.current_word = ""
        self.last_prediction = ""
        self.last_added_time = 0

    def get_word(self):
        return self.current_word