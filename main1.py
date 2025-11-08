

# pip install opencv-contrib-python # some people ask the difference between this and opencv-python
                                    # and opencv-python contains the main packages wheras the other
                                    # contains both main modules and contrib/extra modules
# pip install cvlib # for object detection

# # pip install gtts
# # pip install pygame (used instead of playsound)
#YOLO
import cv2
import cvlib as cv
from cvlib.object_detection import draw_bbox
from gtts import gTTS
import pygame
from food_facts import food_facts




def speech(text):
    print("text=> ",text)
    language = "en"
    output = gTTS(text=text, lang=language, slow=False)

    output.save("./sounds/sound.mp3")
    print("file created => ")
    
    # Play sound using pygame
    pygame.mixer.init()
    pygame.mixer.music.load("./sounds/sound.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)


video = cv2.VideoCapture(0)  # Changed from 2 to 0 for default camera
labels = []

if not video.isOpened():
    print("Error: Could not open camera")
    exit()

while True:
    ret, frame = video.read()
    
    if not ret or frame is None:
        print("Error: Failed to capture frame")
        break
    
    # Bounding box.
    # the cvlib library has learned some basic objects using object learning
    # usually it takes around 800 images for it to learn what a phone is.
    # Using yolov3-tiny for faster and more reliable detection
    bbox, label, conf = cv.detect_common_objects(frame, model='yolov3-tiny')

    output_image = draw_bbox(frame, bbox, label, conf)

    cv2.imshow("Detection", output_image)

    for item in label:
        if item in labels:
            print("item in labels => ", item)
            pass
        else:
            labels.append(item)
            print("labels.append(item) => ", item)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release camera and close windows
video.release()
cv2.destroyAllWindows()

i = 0
new_sentence = []
for label in labels:
    print("for label in labels=> ", label)
    if i == 0:
        new_sentence.append(f"I found a {label}, and, ")
    else:
        new_sentence.append(f"a {label},")

    i += 1

print("new_sentence",new_sentence)
speech(" ".join(new_sentence))
speech("Here are the food facts i found for these items:")

for label in labels:
    try:
        print("labels loop")
        print(f"\n\t{label.title()}")
        food_facts(label)

    except:
        print("No food facts for this item")