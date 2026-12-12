
import streamlit as st
import re

# ----------------------------------------
# STEP 1: Page Configuration
# ----------------------------------------

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="📚",
    layout="wide"
)

# ----------------------------------------
# STEP 2: CUSTOM CSS STYLING
# ----------------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background: linear-gradient(
        135deg,
        #eef2ff 0%,
        #f8fafc 50%,
        #e0f2fe 100%
    );
}

/* Main content width and spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main title */
.main-title {
    background: linear-gradient(
        90deg,
        #312e81,
        #6366f1,
        #0ea5e9
    );
    padding: 28px;
    border-radius: 16px;
    color: white;
    text-align: center;
    font-size: 34px;
    font-weight: 800;
    box-shadow: 0 8px 20px rgba(49,46,129,0.20);
    margin-bottom: 12px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #475569;
    font-size: 16px;
    margin-bottom: 30px;
}

/* Section headings */
h2 {
    color: #312e81 !important;
    font-weight: 750 !important;
}

/* Input fields */
.stTextInput input {
    border: 2px solid #c7d2fe !important;
    border-radius: 9px !important;
    background-color: #ffffff !important;
    color: #1e293b !important;
}

.stTextInput input:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px #c7d2fe !important;
}

/* Add Student button */
.stButton > button {
    background: linear-gradient(
        90deg,
        #4f46e5,
        #2563eb
    );
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 10px 28px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #3730a3,
        #1d4ed8
    );
    transform: translateY(-2px);
    box-shadow: 0 5px 12px rgba(37,99,235,0.25);
}

/* Student records table */
.stTable {
    background-color: white;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(15,23,42,0.08);
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #c7d2fe;
    padding: 22px;
    border-radius: 14px;
    box-shadow: 0 4px 12px rgba(15,23,42,0.08);
}

/* Metric values */
div[data-testid="stMetricValue"] {
    color: #4338ca;
    font-weight: 800;
}

/* Input labels */
label {
    color: #312e81 !important;
    font-weight: 650 !important;
}

/* Success and error messages */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    padding: 25px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------------
# STEP 3: Dashboard Header
# ----------------------------------------

st.markdown(
    '<div class="main-title">📚 Student Grade Manager</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Manage student records and monitor academic performance'
    '</div>',
    unsafe_allow_html=True
)


# ----------------------------------------
# STEP 4: Grade Calculation
# ----------------------------------------

def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# ----------------------------------------
# STEP 5: Initialize Session State
# ----------------------------------------

if "students" not in st.session_state:
    st.session_state.students = []

if "name_error" not in st.session_state:
    st.session_state.name_error = ""

if "mark_error" not in st.session_state:
    st.session_state.mark_error = ""


# ----------------------------------------
# STEP 6: Validate Student Name
# ----------------------------------------

def validate_name():

    name = st.session_state.student_name

    if not name.strip():
        st.session_state.name_error = ""

    elif any(char.isdigit() for char in name):

        st.session_state.name_error = (
            "Numbers are not allowed in student name!"
        )

    elif not all(char.isalpha() or char.isspace()
                 for char in name):

        st.session_state.name_error = (
            "Special characters are not allowed in student name!"
        )

    else:
        st.session_state.name_error = ""


# ----------------------------------------
# STEP 7: Validate Student Marks
# ----------------------------------------

def validate_mark():

    mark = st.session_state.student_mark.strip()

    if not mark:
        st.session_state.mark_error = ""

    elif not re.fullmatch(r"-?\d+", mark):

        st.session_state.mark_error = (
            "Invalid marks! Please enter whole numbers only. "
            "Characters and decimal values are not allowed."
        )

    elif int(mark) < 0:

        st.session_state.mark_error = (
            "Marks cannot be less than 0!"
        )

    elif int(mark) > 100:

        st.session_state.mark_error = (
            "Marks cannot exceed 100!"
        )

    else:
        st.session_state.mark_error = ""


# ----------------------------------------
# STEP 8: Student Input
# ----------------------------------------

st.header("➕ Add a Student")

name = st.text_input(
    "Student Name",
    key="student_name",
    on_change=validate_name
)

if st.session_state.name_error:
    st.error(st.session_state.name_error)


mark = st.text_input(
    "Student Mark",
    key="student_mark",
    placeholder="Enter whole numbers between 0 and 100",
    on_change=validate_mark
)

if st.session_state.mark_error:
    st.error(st.session_state.mark_error)


# ----------------------------------------
# STEP 9: Submit Student Details
# ----------------------------------------

if st.button("➕ Add Student"):

    cleaned_name = name.strip()
    cleaned_mark = mark.strip()

    # Both fields empty
    if not cleaned_name and not cleaned_mark:

        st.error(
            "Both student name and marks are required!"
        )

    # Empty name
    elif not cleaned_name:

        st.error("Please enter the student name.")

    # Empty marks
    elif not cleaned_mark:

        st.error("Please enter the student marks.")

    # Name validation
    elif not all(
        char.isalpha() or char.isspace()
        for char in cleaned_name
    ):

        st.error(
            "Invalid student name! "
            "Only letters and spaces are allowed."
        )

    # Marks validation
    elif not re.fullmatch(r"\d+", cleaned_mark):

        st.error(
            "Invalid marks! Please enter whole numbers only."
        )

    else:

        student_mark = int(cleaned_mark)

        # Marks range validation
        if student_mark < 0:

            st.error("Marks cannot be less than 0!")

        elif student_mark > 100:

            st.error("Marks cannot exceed 100!")

        else:

            student = {
                "Name": cleaned_name,
                "Mark": student_mark,
                "Grade": get_grade(student_mark)
            }

            # Duplicate names are allowed
            st.session_state.students.append(student)

            st.success(
                f"Student '{cleaned_name}' added successfully!"
            )


# ----------------------------------------
# STEP 10: Display Student Records
# ----------------------------------------

st.header("📋 Student Records")

if st.session_state.students:

    st.table(st.session_state.students)

    # Calculate statistics
    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    # Display class statistics
    st.header("📊 Class Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("📈 Class Average", f"{average:.1f}")

    col2.metric("🏆 Highest Mark", highest)

    col3.metric("📉 Lowest Mark", lowest)

else:

    st.info(
        "No student records available. "
        "Please add a student to view the records."
    )


# ----------------------------------------
# STEP 11: Footer
# ----------------------------------------

st.markdown("""
<div class="footer">
    Student Grade Manager | Built with Python & Streamlit
    <br>
    Academic Performance Management Dashboard
</div>
""", unsafe_allow_html=True)
