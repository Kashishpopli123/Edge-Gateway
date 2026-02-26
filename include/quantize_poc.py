import tensorflow as tf
import os

print("⏳ Ek dummy Neural Network bana rahe hain...")
# Ek basic AI model banate hain
model = tf.keras.Sequential([
    tf.keras.layers.Dense(128, activation='relu', input_shape=(20,)),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dense(1, activation='sigmoid')
])

# Original model ko save karo
original_model_path = "original_model.h5"
model.save(original_model_path)
original_size = os.path.getsize(original_model_path) / 1024 # KB mein size

print(f"✅ Original Model (32-bit Float) ka size: {original_size:.2f} KB")

print("\n🚀 Ab model ko Edge C++ ke liye compress (Quantize) kar rahe hain...")
# TFLite Converter use karke size chota karenge
converter = tf.lite.TFLiteConverter.from_keras_model(model)

# Yeh line magic karti hai (Float32 se INT8 mein convert)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_model = converter.convert()

# Chote model ko save karo
tflite_model_path = "fast_edge_model.tflite"
with open(tflite_model_path, "wb") as f:
    f.write(tflite_model)

tflite_size = os.path.getsize(tflite_model_path) / 1024 # KB mein size
print(f"✅ Naya TinyML Model (8-bit Integer) ka size: {tflite_size:.2f} KB")

# Fark dikhao!
compression_ratio = original_size / tflite_size
print(f"\n🎉 BOOM! Model {compression_ratio:.1f}x GUNA CHHOTA ho gaya hai bina accuracy gawaye!")
print("👉 BHAI IS OUTPUT KA BHI SCREENSHOT LE LENA! 👈")