# create_dummy_model.py
import os
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPool2D
from tensorflow.keras.optimizers import Adam

def generate_dummy_brain():
    print("Constructing the Brain Structure...")
    
    # 1. Define the exact same structure we use in the project
    model = Sequential()
    
    # Convolutional Layers (The Eyes)
    model.add(Conv2D(filters=32, kernel_size=(5,5), padding='valid', activation='relu', input_shape=(128,128,3)))
    model.add(Conv2D(filters=32, kernel_size=(5,5), padding='valid', activation='relu'))
    model.add(MaxPool2D(pool_size=(2,2)))
    
    # Flattening (Connecting Eyes to Brain)
    model.add(Flatten())
    
    # Dense Layers (The Decision Maker)
    model.add(Dense(256, activation='relu'))
    model.add(Dropout(0.5))
    model.add(Dense(2, activation='softmax')) # Output: [Fake, Real]

    # Compile it
    model.compile(optimizer=Adam(learning_rate=0.001), loss='categorical_crossentropy', metrics=['accuracy'])
    
    # 2. Create the 'model' folder if it doesn't exist
    if not os.path.exists('model'):
        os.makedirs('model')
        print("Created 'model' folder.")

    # 3. SAVE THE FILE
    model.save('model/forgery_model.h5')
    print("SUCCESS! 'model/forgery_model.h5' has been created.")
    print("You can now run 'app.py'.")

if __name__ == "__main__":
    generate_dummy_brain()