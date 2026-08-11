import streamlit as st

from services.report_service import generate_report


def show():

    st.title("📄 AI Report Generator")

    st.info(
        "This report is generated from the incidents recorded in UrbanVision AI."
    )

    if st.button("📄 Generate Latest Report"):

        with st.spinner("Generating report..."):

            report = generate_report()

        st.success("✅ Report generated successfully!")

        st.text_area(
            "Generated Report",
            report,
            height=500
        )

        st.download_button(
            "⬇️ Download Report",
            report,
            file_name="UrbanVision_AI_Report.txt",
            mime="text/plain"
        )