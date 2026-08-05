import cv2
from src.realtime.camera import Camera
from src.preprocessing.hand_detector import HandDetector
from src.preprocessing.landmark_extractor import LandmarkExtractor
from src.realtime.predictor import Predictor
from src.realtime.stable_predictor import StablePredictor
from src.realtime.word_builder import WordBuilder
from src.realtime.sentence_builder import SentenceBuilder
from src.speech.tts import TextToSpeech

camera = Camera()
detector = HandDetector()
extractor = LandmarkExtractor()
predictor = Predictor()
stable= StablePredictor()
word_builder = WordBuilder()
sentence_builder= SentenceBuilder()
tts = TextToSpeech()

while True:
    frame = camera.read()
    if frame is None:
        break

    results = detector.detect(frame)

    if results.multi_hand_landmarks:

        # Draw landmarks
        for hand in results.multi_hand_landmarks:
            detector.drawer.draw_landmarks(frame,hand,
                detector.mp_hands.HAND_CONNECTIONS
            )

        # Extract landmarks
        landmarks = extractor.extract(results)

        # Predict sign
        label, confidence = predictor.predict(landmarks)
        stable_label= stable.update(label)
        current_word= word_builder.update(stable_label)

        # Show prediction
        cv2.putText(
            frame,f"prediction:{stable_label}",(20,40),
            cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2
        )
        cv2.putText(frame,f"confidence:{confidence * 100:.2f}%",
                    (20,80),cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,(255,255,0),2
        )
        cv2.putText(frame,f"word:{current_word}",(20,120),
                    cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,0,255),2
        )
        cv2.putText(frame,f"sentence:{sentence_builder.get_sentence()}",
                    (20,160),cv2.FONT_HERSHEY_SIMPLEX,0.8,
                    (0,165,255),2
        )
        

    cv2.imshow("AI Sign Language Translator", frame)

    key= cv2.waitKey(1) & 0xFF
    if key== ord('q'):
        break
    elif key== ord('c'):
        word_builder.clear()
        sentence_builder.clear()
    elif key == ord('n'):
        sentence_builder.add_word(current_word)
        word_builder.clear()
    elif key == ord('s'):
        tts.speak(sentence_builder.get_sentence())
        
camera.release()
cv2.destroyAllWindows()