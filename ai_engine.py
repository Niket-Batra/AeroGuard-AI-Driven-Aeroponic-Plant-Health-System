# ai_engine.py

import tensorflow as tf
import numpy as np
from PIL import Image
import streamlit as st
from data_model import AEROPONICS_CLASSES
import os 

class AeroponicsClassifier:
    def __init__(self, model_path):
        self.model_path = model_path
        self.class_names = AEROPONICS_CLASSES 
        self.model = self._load_model() 

    @st.cache_resource
    def _load_model(_self):
        """
        Private Method: Loads the AI Model file (.h5) into memory.
        """
        model_file = _self.model_path

        if not os.path.exists(model_file):
             st.error(f"FATAL ERROR: AI Model file '{model_file}' not found.")
             st.warning("Please verify the file is in the same folder as app.py.")
             return None
             
        try:
            return tf.keras.models.load_model(model_file)
        except Exception as e:
            st.error(f"LOAD ERROR: Model file failed to load. Details: {e}")
            st.warning("Possible Solution: Check TensorFlow/Keras versions used for training and deployment.")
            return None

    def predict(self, image):
        """
        Public Method: Takes a PIL Image object, processes it, and returns the prediction.
        """
        if self.model is None:
            return "Model Not Loaded", 0
        
        if image.mode != 'RGB':
            image = image.convert('RGB') 
        
        img = image.resize((150, 150)) 
        img_array = np.array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0 
        
        # 2. Prediction (The AI calculation)
        predictions = self.model.predict(img_array)
        predicted_index = np.argmax(predictions[0]) 
        confidence = np.max(predictions[0]) * 100 
        
        # 3. Result Retrieval
        if predicted_index >= len(self.class_names):
            return "Index Mismatch (Error)", 0 
            
        return self.class_names[predicted_index], confidence