

import face_recognition

import threading
from util import get_all_images_from_folder

# Example usage
folder_path = './known'
known_images = get_all_images_from_folder(folder_path)


def test_face_recognition_async(image_detected, callback):

    def worker():
        try:
            for image_path in known_images:
                known_image = face_recognition.load_image_file(image_path)
                known_encoding = face_recognition.face_encodings(known_image)
                if not known_encoding:
                    continue  # No face detected in known image
                known_encoding = known_encoding[0]

                unknown_image = face_recognition.load_image_file(image_detected)
                unknown_encoding = face_recognition.face_encodings(unknown_image)
                if not unknown_encoding:
                    continue  # No face detected in detected image
                unknown_encoding = unknown_encoding[0]

                result = face_recognition.compare_faces([known_encoding], unknown_encoding)[0]
                if result:
                    print(f"Match found with {image_path}")
                    callback(True)
                    return

            print("No match found.")
            callback(False)

        except Exception as e:
            print(f"Error during face recognition: {e}")
            callback(False)

    threading.Thread(target=worker).start()

def on_recognition_done(found):
    if found:
        print(f"✅ Face matched.{ found}")
    else:
        print("❌ Face not recognized.")
