
import play as st

st.title("FIND YOUR CAREER INTEREST")
st.write("Discover a career based on your interests!")

name = st.text_input("Enter your name:")
age = st.number_input("Enter your age:", min_value=1, max_value=100)

subject = st.selectbox(
    "Choose your favourite subject:",
    ["Mathematics", "Computer Science", "Biology",
     "Physics", "Chemistry", "Statistics", "Psychology"]
)

skill = st.selectbox(
    "Choose your skill:",
    ["Programming", "Creativity", "Communication"]
)

if st.button("Find My Career"):
    if not name:
        st.warning("Please enter your name.")
    else:
        st.write("Hello", name)

        if subject == "Mathematics" and skill == "Programming":
            career = "Data Scientist"
        elif subject == "Computer Science" and skill == "Programming":
            career = "Software Engineer"
        elif subject == "Biology" and skill == "Communication":
            career = "Doctor"
        elif subject == "Psychology" and skill == "Communication":
            career = "Teacher"
        elif skill == "Creativity":
            career = "Graphic Designer"
        else:
            career = "No exact match found. Try different options."

        st.success("Recommended Career: " + career)
