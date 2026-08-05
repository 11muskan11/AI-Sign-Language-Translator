from collections import deque
from collections import Counter

class StablePredictor:
    def __init__(self,buffer_size=15):
        self.buffer = deque(maxlen=buffer_size)

    def update(self,prediction):
        if prediction != "":
            self.buffer.append(prediction)
        if len(self.buffer)< self.buffer.maxlen:
            return ""

        counter=Counter(self.buffer)
        prediction,count = counter.most_common(1)[0]

        if count>= self.buffer.maxlen*0.7:
            return prediction

        return ""