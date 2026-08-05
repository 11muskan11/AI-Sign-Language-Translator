import cv2
from src.realtime.camera import Camera
from src.preprocessing.hand_detector import HandDetector
from src.preprocessing.landmark_extractor import LandmarkExtractor
from src.realtime.predictor import Predictor
from src.realtime.stable_predictor import StablePredictor

camera = Camera()
detector = HandDetector()
extractor = LandmarkExtractor()
predictor = Predictor()
stable= StablePredictor()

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

        # Show prediction
        cv2.putText(
            frame,f"prediction:{stable_label}",(20,40),
            cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2
        )
        cv2.putText(frame,f"confidence:{confidence * 100:.2f}%",
                    (20,80),cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,(255,255,0),2)

    cv2.imshow("AI Sign Language Translator", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()