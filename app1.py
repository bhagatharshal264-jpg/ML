import streamlit as st
import joblib
import numpy as np

# --------------------------------------------------
# Load Model
# --------------------------------------------------
model = joblib.load("model.joblib")

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Career Package Predictor",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS
# --------------------------------------------------
st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

.title {
    font-size: 42px;
    font-weight: 700;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #666;
    font-size: 18px;
    margin-bottom: 35px;
}

.card {
    padding: 30px;
    border-radius: 20px;
    background: white;
    box-shadow: 0px 5px 20px rgba(0,0,0,0.08);
    margin-top: 20px;
}

.result {
    font-size: 40px;
    font-weight: 700;
    text-align: center;
    margin: 15px;
}

.small-text {
    text-align: center;
    color: #666;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Header
# --------------------------------------------------
st.markdown(
    '<div class="title">🎓 Career Package Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Predict your expected package based on your CGPA using Machine Learning'
    '</div>',
    unsafe_allow_html=True
)

# --------------------------------------------------
# Main Layout
# --------------------------------------------------
col1, col2 = st.columns([1, 1.4])

# --------------------------------------------------
# Input Section
# --------------------------------------------------
with col1:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("📊 Enter Your Academic Details")

    cgpa = st.slider(
        "Select your CGPA",
        min_value=0.0,
        max_value=10.0,
        value=7.0,
        step=0.1
    )

    st.metric(
        label="Your CGPA",
        value=f"{cgpa:.1f} / 10"
    )

    # CGPA progress
    st.progress(cgpa / 10)

    if cgpa < 5:
        st.warning("⚠️ Low CGPA — focus on improving your academic performance.")
    elif cgpa < 7:
        st.info("📚 Average CGPA — there is good scope for improvement.")
    elif cgpa < 8.5:
        st.success("👍 Good CGPA — you're on the right track!")
    else:
        st.success("🔥 Excellent CGPA — strong academic profile!")

    predict_button = st.button(
        "🚀 Predict My Package",
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)


# --------------------------------------------------
# Prediction Section
# --------------------------------------------------
with col2:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("💼 Prediction Result")

    if predict_button:

        try:
            # Convert input to 2D array
            input_data = np.array([[cgpa]])

            # Prediction
            prediction = model.predict(input_data)

            predicted_package = prediction[0]

            # Display prediction
            st.markdown(
                f'<div class="result">💰 {predicted_package}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="small-text">'
                'Predicted package based on your CGPA'
                '</div>',
                unsafe_allow_html=True
            )

            st.divider()

            # Career feedback
            try:
                package_value = float(predicted_package)

                if package_value < 3:
                    st.warning(
                        "💡 Entry-level package range. "
                        "Focus on skills, internships and projects."
                    )

                elif package_value < 6:
                    st.info(
                        "📈 Decent starting package. "
                        "Building strong technical skills can help you grow faster."
                    )

                elif package_value < 10:
                    st.success(
                        "🔥 Strong predicted package! "
                        "Keep developing your technical and communication skills."
                    )

                else:
                    st.success(
                        "🚀 Excellent predicted package!"
                    )

            except:
                st.info(
                    "Your model has successfully predicted the package."
                )

        except Exception as e:

            st.error(f"❌ Error occurred: {e}")

    else:

        st.info(
            "👈 Select your CGPA and click "
            "**Predict My Package** to see the result."
        )

    st.markdown('</div>', unsafe_allow_html=True)


# --------------------------------------------------
# Footer / Information
# --------------------------------------------------

st.divider()

st.subheader("📌 How does it work?")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("### 1️⃣ Enter CGPA")
    st.write("Provide your CGPA between 0 and 10.")

with c2:
    st.markdown("### 2️⃣ ML Prediction")
    st.write("Your CGPA is passed to the trained ML model.")

with c3:
    st.markdown("### 3️⃣ Package")
    st.write("The model predicts the expected package.")

st.caption(
    "⚠️ This prediction is based only on CGPA and should be treated as an estimate."
)