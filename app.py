import streamlit as st
from PIL import Image
import folium
from streamlit_folium import st_folium
from detector import detect_sonar
from report import generate_report
import os


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AquaGuard AI",
    page_icon="🌊",
    layout="wide"
)
# ==========================================
# CUSTOM AQUAGUARD STYLE
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 20px;
    font-weight: 500;
}

.description {
    font-size: 16px;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "analyzed" not in st.session_state:
    st.session_state.analyzed = False

if "detections" not in st.session_state:
    st.session_state.detections = []


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🌊 AquaGuard AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Underwater Marine Debris & Anomaly Detection'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="description">'
    'Analyze Side-Scan Sonar imagery using AI to detect '
    'potential underwater marine debris and anomalies.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# UPLOAD
# ==========================================

st.header("📤 Upload Side-Scan Sonar Image")

uploaded_file = st.file_uploader(
    "Choose a sonar image",
    type=["jpg", "jpeg", "png"]
)


# ==========================================
# IF IMAGE UPLOADED
# ==========================================

if uploaded_file is not None:

    # Save uploaded image temporarily
    upload_path = "sample_images/uploaded_sonar.jpg"

    with open(upload_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    image = Image.open(uploaded_file)

    st.success("✅ Sonar image uploaded successfully!")

    st.image(
        image,
        caption="Uploaded Side-Scan Sonar Image",
        use_container_width=True
    )

    st.write("")


    # ======================================
    # ANALYZE BUTTON
    # ======================================
    output_path = "sample_images/detected_sonar.jpg"
    if st.button(
        "🔍 Analyze Sonar Image",
        type="primary"
    ):

        with st.spinner(
            "🤖 AI is analyzing the sonar image..."
        ):

            output_path = (
                "sample_images/detected_sonar.jpg"
            )

            try:

                detections = detect_sonar(
                    upload_path,
                    output_path
                )

                st.session_state.detections = detections
                st.session_state.analyzed = True

            except Exception as error:

                st.error(
                    f"AI detection error: {error}"
                )

                st.session_state.analyzed = False


    # ======================================
    # DISPLAY RESULTS
    # ======================================

    if st.session_state.analyzed:

        detections = st.session_state.detections

        st.success(
            "✅ AI analysis completed successfully!"
        )

        st.divider()

        # ==================================
        # RESULTS HEADER
        # ==================================

        st.header("🔎 AI Detection Results")


        # ----------------------------------
        # NO DETECTIONS
        # ----------------------------------

        if len(detections) == 0:

            st.warning(
                "⚠️ No confident object detected."
            )

            st.info(
                "The sonar image did not contain an "
                "object above the confidence threshold."
            )


        # ----------------------------------
        # DETECTIONS FOUND
        # ----------------------------------

        else:

            # Highest confidence detection
            best_detection = max(
                detections,
                key=lambda x: x["confidence"]
            )

            object_name = best_detection["class"]

            confidence = best_detection["confidence"]

            confidence_percent = confidence * 100


            # Risk status
            if confidence >= 0.70:

                risk = "HIGH"
                risk_icon = "🔴"

            elif confidence >= 0.40:

                risk = "MEDIUM"
                risk_icon = "🟠"

            else:

                risk = "NEEDS VERIFICATION"
                risk_icon = "🟡"


            # ==================================
            # METRICS
            # ==================================

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Detected Objects",
                    len(detections)
                )

            with col2:

                st.metric(
                    "AI Confidence",
                    f"{confidence_percent:.1f}%"
                )

            with col3:

                st.metric(
                    "Risk Status",
                    risk
                )


            st.divider()


            # ==================================
            # DETECTED IMAGE
            # ==================================

            st.subheader(
                "🎯 AI Annotated Sonar Image"
            )

            st.image(
                output_path,
                caption=(
                    f"Detected: {object_name} "
                    f"({confidence_percent:.1f}%)"
                ),
                use_container_width=True
            )


            # ==================================
            # OBJECT INFORMATION
            # ==================================

            st.subheader(
                "📌 Detection Information"
            )

            info_col1, info_col2 = st.columns(2)


            with info_col1:

                st.write(
                    f"**Object:** {object_name}"
                )

                st.write(
                    f"**AI Confidence:** "
                    f"{confidence_percent:.2f}%"
                )

                st.write(
                    f"**Risk Status:** "
                    f"{risk_icon} {risk}"
                )


            with info_col2:

                st.write(
                    "**Detection Type:** "
                    "Side-Scan Sonar Object Detection"
                )

                st.write(
                    "**Model:** "
                    "Pretrained Sonar Detection Model"
                )

                st.write(
                    "**Bounding Box:** "
                    f"{best_detection['box']}"
                )


            # ==================================
            # RECOMMENDED ACTION
            # ==================================

            st.subheader(
                "⚠️ Recommended Action"
            )

            if risk == "HIGH":

                st.error(
                    "High priority inspection recommended."
                )

            elif risk == "MEDIUM":

                st.warning(
                    "Further inspection recommended."
                )

            else:

                st.info(
                    "Human verification recommended "
                    "before taking action."
                )


            # ==================================
            # LOCATION MAP
            # ==================================

            st.divider()

            st.header(
                "🗺️ Detection Location"
            )

            latitude = 15.4909
            longitude = 73.8278


            st.write(
                f"**Latitude:** {latitude}"
            )

            st.write(
                f"**Longitude:** {longitude}"
            )


            marine_map = folium.Map(
                location=[
                    latitude,
                    longitude
                ],
                zoom_start=10
            )


            folium.Marker(
                [
                    latitude,
                    longitude
                ],
                popup=(
                    f"{object_name} - "
                    f"{confidence_percent:.1f}%"
                ),
                tooltip="🔎 AI Detection"
            ).add_to(marine_map)


            st_folium(
                marine_map,
                width=900,
                height=450
            )


            # ==================================
            # PDF REPORT
            # ==================================

            st.divider()

            st.header(
                "📄 Detection Report"
            )


            os.makedirs(
                "reports",
                exist_ok=True
            )


            report_file = (
                "reports/"
                "AquaGuard_Detection_Report.pdf"
            )


            generate_report(
                report_file,
                object_name,
                confidence,
                risk,
                latitude,
                longitude,
                "Estimated"
            )


            with open(
                report_file,
                "rb"
            ) as file:

                st.download_button(
                    label=(
                        "📥 Download AI Detection Report"
                    ),
                    data=file,
                    file_name=(
                        "AquaGuard_AI_Report.pdf"
                    ),
                    mime="application/pdf"
                )

else:

    st.info(
        "📤 Please upload a Side-Scan Sonar image "
        "to begin analysis."
    )