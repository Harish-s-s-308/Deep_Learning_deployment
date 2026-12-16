# import laibraries
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image,ImageOps

# load trained CNN model

model = tf.keras.models.load_model("mnist_cnn.keras")
#create webapplication
st.title("MNIST Digit Classifier")
st.write("Upload a handwriten digit image")

#Upload image
upload_file = st.file_uploader(
  "Upload Image",
  type = ["png","jpg","jpeg"]
)

#process upload image

if upload_file is not None:
  image = Image.open(upload_file).convert("L")
  st.image(image,caption = "Upload Image")
  image = image.resize((28,28))

#conver image to array
   image_array = np.array(image)
   image_array = 255 - image_array
  
  # normalize image
  
   image_array = image_array/255.0
  
  #reshape image
  
   image_array = image_array.reshape(1,28,28,1)
  
  #predict image
  
   prediction = model.predict(image_array)
   predict_digit = np.argmax(prediction)*100
  
  #Display result
  
   st.succes(f"predict digit:{predict_digit}")
   st.write(f"Confidence:{Confidence:.2f}%")

              










  
