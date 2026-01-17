import streamlit as st
import model
import speech_recognition as sr

if "text_area_content" not in st.session_state:
    st.session_state.text_area_content = ""

def update_text(new_text):
    st.session_state.text_area_content = new_text
    
st.title("Multi Language Translator")

col1,col2 = st.columns(2)
with col1:
    input_language = st.selectbox("Input Language", ["Arabic","English", "Spanish", "French", "German", "Chinese"])
    text1 = st.text_area("Enter your thoughts here:")
with col2:
    output_language = st.selectbox("Output Language", ["Arabic", "English", "Spanish", "French", "German"])
    
    
if st.button("Translate"):
    value= model.translator(input_language,output_language,text1)
    with col2:
        text2 = st.text_area("Translated Text",value=  value)
    # update_text(value)
    model.play_audio(value,output_language)
    

    
st.divider()

recognizer = sr.Recognizer()
recognized_text = st.empty()
translated_text = st.empty()
if st.button("Start Real-Time Translation"):
    st.info("Listening... Press 'Stop Translation' to end.")
    stop_button = st.button("Stop Translation")
    
    while not stop_button:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source, timeout=4)  

                recognized_text_content = recognizer.recognize_google(audio, language=model.get_language_code(input_language))
                recognized_text.write(f"Recognized Text: {recognized_text_content}")


                translation = model.translator(input_language,output_language,recognized_text_content)
                translated_text.write(f"Translated Text: {translation}")
                model.play_audio(translation,output_language)

        except sr.UnknownValueError:
            recognized_text.write("Could not understand audio")
        except sr.RequestError as e:
            st.error(f"Could not request results; {e}")
            
