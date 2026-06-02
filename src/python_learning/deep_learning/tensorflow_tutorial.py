"""
Deep Learning with TensorFlow and Keras
Building neural networks for complex tasks.

Key Concepts:
- Tensors and tensor operations
- Building neural networks with Keras
- Training and evaluation
- Convolutional Neural Networks (CNN)
- Recurrent Neural Networks (RNN)

Note: Examples show architecture; actual training requires TensorFlow installation
"""


def demonstrate_tensorflow_basics():
    """
    Demonstrates TensorFlow fundamentals.
    
    Use Case: Building deep learning models for image and text classification
    """
    print("=" * 70)
    print("DEEP LEARNING: TensorFlow and Keras Basics")
    print("=" * 70)
    
    print("\n1. TENSOR BASICS")
    print("   import tensorflow as tf")
    print("   scalar = tf.constant(5)  # Single value")
    print("   vector = tf.constant([1, 2, 3])  # 1D array")
    print("   matrix = tf.constant([[1, 2], [3, 4]])  # 2D array")
    print("   tensor = tf.random.normal([2, 3, 4])  # 3D tensor")
    
    print("\n2. BUILDING A NEURAL NETWORK")
    print("   from tensorflow import keras")
    print("   model = keras.Sequential([")
    print("       keras.layers.Dense(128, activation='relu', input_shape=(784,)),")
    print("       keras.layers.Dropout(0.2),")
    print("       keras.layers.Dense(64, activation='relu'),")
    print("       keras.layers.Dense(10, activation='softmax')")
    print("   ])")
    
    print("\n3. MODEL COMPILATION")
    print("   model.compile(")
    print("       optimizer='adam',")
    print("       loss='categorical_crossentropy',")
    print("       metrics=['accuracy']")
    print("   )")
    
    print("\n4. MODEL TRAINING")
    print("   history = model.fit(")
    print("       X_train, y_train,")
    print("       epochs=10,")
    print("       batch_size=32,")
    print("       validation_split=0.2")
    print("   )")
    
    print("\n" + "=" * 70)


def demonstrate_neural_networks():
    """
    Demonstrates different neural network architectures.
    
    Use Case: Image recognition, sequence prediction, etc.
    """
    print("\n" + "=" * 70)
    print("NEURAL NETWORK ARCHITECTURES")
    print("=" * 70)
    
    print("\n1. CONVOLUTIONAL NEURAL NETWORK (CNN)")
    print("   Use Case: Image classification, object detection")
    print("   Code Example:")
    print("   model = keras.Sequential([")
    print("       keras.layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),")
    print("       keras.layers.MaxPooling2D((2,2)),")
    print("       keras.layers.Conv2D(64, (3,3), activation='relu'),")
    print("       keras.layers.MaxPooling2D((2,2)),")
    print("       keras.layers.Flatten(),")
    print("       keras.layers.Dense(64, activation='relu'),")
    print("       keras.layers.Dense(10, activation='softmax')")
    print("   ])")
    
    print("\n2. RECURRENT NEURAL NETWORK (RNN/LSTM)")
    print("   Use Case: Time series prediction, text generation")
    print("   Code Example:")
    print("   model = keras.Sequential([")
    print("       keras.layers.LSTM(128, input_shape=(sequence_length, features)),")
    print("       keras.layers.Dropout(0.2),")
    print("       keras.layers.LSTM(64),")
    print("       keras.layers.Dense(32, activation='relu'),")
    print("       keras.layers.Dense(output_dim)")
    print("   ])")
    
    print("\n3. TRANSFER LEARNING")
    print("   Use Case: Leveraging pre-trained models for custom tasks")
    print("   Code Example:")
    print("   base_model = keras.applications.MobileNetV2(")
    print("       input_shape=(224,224,3),")
    print("       include_top=False,")
    print("       weights='imagenet'")
    print("   )")
    print("   model = keras.Sequential([")
    print("       base_model,")
    print("       keras.layers.GlobalAveragePooling2D(),")
    print("       keras.layers.Dense(256, activation='relu'),")
    print("       keras.layers.Dense(num_classes, activation='softmax')")
    print("   ])")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    demonstrate_tensorflow_basics()
    demonstrate_neural_networks()
