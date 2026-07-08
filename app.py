# # import streamlit as st
# # import numpy as np

# # data = np.random.randn(1000)

# # st.title("Histograms")

# # hist_value, hist_bins = np.histogram(data, bins=20)

# # st.bar_chart(hist_value)
# import streamlit as st
# import pandas as pd
# import numpy as np
# import tensorflow as tf

# st.title('X-Ray Image Classifier')
# img_size = 100
# PRETRAINED_MODEL_PATH = "custom_pre_trained_model_10.h5"
# CATEGORIES = ["NORMAL", "PNEUMONIA"]

# model = tf.keras.models.load_model(PRETRAINED_MODEL_PATH)
# print('Model Loaded')


# def load_classifier():
#     st.subheader("Upload an X-Ray image to detect if it is Normal or Pneumonia")
#     file = st.file_uploader(label=" ", type = ['jpeg'])

#     if file!= None:
#         img=tf.keras.preprocessing.image.load_img(file, target_size=(img_size,img_size))
#         new_array=tf.keras.preprocessing.image.img_to_array(img)
#         new_array = new_array.reshape(-1,img_size,img_size,3)
#         st.image(file)
#         st.write("")
#         st.write("")
            
#         if st.button("PREDICT"):
#             #Making prediction
#             preds = "" 
#             prediction=model.predict(new_array/255.0)
#             print(prediction)
#             print(round(prediction[0][0]))
#             preds = CATEGORIES[int(round(prediction[0][0]))] + " - " +  str(round(prediction[0][0]*100,2)) + "%"
#             st.write(preds)

# def main():
#     load_classifier()


# if __name__ == "__main__":
# 	main()
import streamlit as st
import pandas as pd
import numpy as np
import tensorflow as tf
from io import BytesIO
from PIL import Image

# html_temp = """
# <div style="background-color:red;padding:10px">
# <h2 style="color:white;text-align:center;">X-Ray Image Classifier</h2>
# </div>
# """

# st.markdown(html_temp, unsafe_allow_html=True)

# img_size = 100
# CATEGORIES = ["NORMAL", "PNEUMONIA"]

# # Load the trained model
# model = tf.keras.models.load_model("custom_pre_trained_model_10.h5")
# print("Model Loaded")


# def load_classifier():

#     st.subheader("Upload an X-Ray image to detect if it is Normal or Pneumonia")

#     file = st.file_uploader(
#         label=" ",
#         type=["jpeg", "jpg", "png"]
#     )

#     if file != None:

#         # Convert uploaded file to in-memory Image object
#         # img = Image.open(BytesIO(file.read()))
#         img = Image.open(BytesIO(file.read())).convert("RGB")

#         # Resize image
#         img = img.resize((img_size, img_size))

#         # Convert image to array
#         new_array = tf.keras.preprocessing.image.img_to_array(img)

#         # Reshape for prediction
#         new_array = new_array.reshape(-1, img_size, img_size, 3)

#         # Display uploaded image
#         st.image(file)

#         st.write("")
#         st.write("")

#         if st.button("PREDICT"):

#             # Making prediction
#             preds = ""

#             prediction = model.predict(new_array / 255.0)

#             print(prediction)
#             print(round(prediction[0][0]))

#             preds = (
#                 CATEGORIES[int(round(prediction[0][0]))]
#                 + " - "
#                 + str(round(prediction[0][0] * 100, 2))
#                 + "%"
#             )

#             st.write(preds)


# def main():
#     load_classifier()


# if __name__ == "__main__":
#     main()
html_temp = """
<div style="background-color:red;padding:10px">
<h2 style="color:white;text-align:center;">X-Ray Image Classifier</h2>
</div>
"""

st.markdown(html_temp, unsafe_allow_html=True)

img_size = 100
CATEGORIES = ["NORMAL", "PNEUMONIA"]

# Load the trained model
model = tf.keras.models.load_model("custom_pre_trained_model_10.h5")
print("Model Loaded")


def load_classifier():

    st.markdown(
        """
        <h4 style="white-space: nowrap;">
        Upload an X-Ray image to detect if it is Normal or Pneumonia
        </h4>
        """,
        unsafe_allow_html=True,
    )

    file = st.file_uploader(
        label=" ",
        type=["jpeg", "jpg", "png"]
    )

    if file is not None:

        # Convert uploaded file to in-memory Image object
        img = Image.open(BytesIO(file.read())).convert("RGB")

        # Resize image
        img = img.resize((img_size, img_size))

        # Convert image to array
        new_array = tf.keras.preprocessing.image.img_to_array(img)

        # Reshape for prediction
        new_array = new_array.reshape(-1, img_size, img_size, 3)

        # Display uploaded image
        st.image(file, use_container_width=True)

        st.write("")
        st.write("")

        if st.button("PREDICT"):

            # Making prediction
            prediction = model.predict(new_array / 255.0)

            print(prediction)
            print(round(prediction[0][0]))

            preds = (
                CATEGORIES[int(round(prediction[0][0]))]
                + " - "
                + str(round(prediction[0][0] * 100, 2))
                + "%"
            )

            st.write(preds)


def main():
    load_classifier()


if __name__ == "__main__":
    main()