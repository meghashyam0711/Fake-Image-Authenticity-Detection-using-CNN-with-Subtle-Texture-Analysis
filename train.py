import os
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPool2D
from tensorflow.keras.optimizers import Adam

from ela_helper import convert_to_ela_image

IMAGE_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 10
DATASET_PATH = 'dataset'

MAX_IMAGES_PER_CLASS = 50000 

def prepare_image(image_path):
    """
    Converts to ELA, resizes, and normalizes.
    """
    try:
        image = convert_to_ela_image(image_path, 90).resize(IMAGE_SIZE)
        return np.array(image, dtype=np.float32) / 255.0
    except:
        return None

def load_data():
    X = [] 
    Y = [] 
    
    print(f"Initializing High-Performance Mode (Limit: {MAX_IMAGES_PER_CLASS} per class)...")
    
    path_real = os.path.join(DATASET_PATH, 'real')
    if os.path.exists(path_real):
        count = 0
        print("Loading Real Images...")
        for img_name in os.listdir(path_real):
            if count >= MAX_IMAGES_PER_CLASS: break 
            
            img_path = os.path.join(path_real, img_name)
            processed_img = prepare_image(img_path)
            
            if processed_img is not None:
                X.append(processed_img)
                Y.append(1)
                count += 1
                if count % 1000 == 0: print(f"Loaded {count} Real images...")
    
    path_fake = os.path.join(DATASET_PATH, 'fake')
    if os.path.exists(path_fake):
        count = 0
        print("Loading Fake Images...")
        for img_name in os.listdir(path_fake):
            if count >= MAX_IMAGES_PER_CLASS: break 
            
            img_path = os.path.join(path_fake, img_name)
            processed_img = prepare_image(img_path)
            
            if processed_img is not None:
                X.append(processed_img)
                Y.append(0)
                count += 1
                if count % 1000 == 0: print(f"Loaded {count} Fake images...")

    X = np.array(X)
    Y = to_categorical(Y, 2)
    print(f"Final Dataset Size: {len(X)} images.")
    return X, Y


X, Y = load_data()

if len(X) == 0:
    print("Error: No images found. Check your folders.")
    exit()

x_train, x_val, y_train, y_val = train_test_split(X, Y, test_size = 0.2, random_state=5)

model = Sequential()
model.add(Conv2D(filters=32, kernel_size=(5,5), padding='valid', activation='relu', input_shape=(128,128,3)))
model.add(Conv2D(filters=32, kernel_size=(5,5), padding='valid', activation='relu'))
model.add(MaxPool2D(pool_size=(2,2)))
model.add(Flatten())
model.add(Dense(256, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(2, activation='softmax'))

model.compile(optimizer=Adam(learning_rate=0.001), loss='categorical_crossentropy', metrics=['accuracy'])

print("Starting Training...")
history = model.fit(x_train, y_train, batch_size=BATCH_SIZE, epochs=EPOCHS, validation_data=(x_val, y_val))

if not os.path.exists('model'):
    os.makedirs('model')
    
model.save('model/forgery_model.h5')
print("SUCCESS! Model saved to 'model/forgery_model.h5'")