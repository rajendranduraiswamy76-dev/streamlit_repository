import streamlit as st

st.title("Hello Streamlit-er 👋")
st.markdown(
    """ 
    This is a playground for you to try Streamlit and have fun. 

    **There's :rainbow[so much] you can build!**
    
    Additional details about Streamlit and its features can be found in the [Streamlit documentation](https://docs.streamlit.io/).
    
    We prepared a few examples for you to get started. Just 
    click on the buttons above and discover what you can do 
    with Streamlit. 
    """
)

# Examples of Streamlit components
#test files
st.title("Hello Welcome to AI 👋")


st.text("Fixed width text")
st.markdown("_Markdown_")
st.latex(r""" e^{i\pi} + 1 = 0 """)
st.title("My title")
st.header("My header")
st.subheader("My sub")
st.code("for i in range(8): foo()")
st.badge("New")
st.html("<p>Hi!</p>")
st.iframe("https://www.microsoft.com", height=600)

if st.button("Send balloons!"):
    st.balloons()
