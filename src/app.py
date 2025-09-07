#app.py 
import streamlit as st
import json
import pandas as pd
from streamlit_option_menu import option_menu
from streamlit_pdf_viewer import pdf_viewer
from helper import extract_structured_data_dynamic, json_to_dataframe
from style import CSS
from PIL import Image
import os

st.set_page_config(
    page_title="Invoice Parser",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(CSS, unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1> 📄 Invoice Parser</h1>
    <p>Your AI-powered Invoice Parser</p>
</div>
""", unsafe_allow_html=True)

# Option menu for navigation
selected = option_menu(
    menu_title=None,
    options=["Extract Invoice", "View as Table"],
    icons=["file-earmark-text", "table"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {
            "padding": "0!important",
            "background-color": "transparent",
            "border-radius": "10px",
        },
        "icon": {
            "color": "#ffffff",
            "font-size": "18px"
        },
        "nav-link": {
            "font-size": "16px",
            "text-align": "center",
            "margin": "2px",
            "padding": "10px 20px",
            "border-radius": "8px",
            "color": "#ffffff",
            "background-color": "rgba(255, 255, 255, 0.1)",
            "border": "1px solid rgba(255, 255, 255, 0.2)",
            "--hover-color": "rgba(255, 255, 255, 0.2)",
            "transition": "all 0.3s ease",
        },
        "nav-link-selected": {
            "background-color": "#6F4CAF",
            "color": "#ffffff",
            "border": "1px solid #4CAF50",
            "box-shadow": "0 2px 8px rgba(76, 175, 80, 0.3)",
        },
    },
)


if selected == "Extract Invoice":
    uploaded_file = st.file_uploader(
        "Upload Invoice (PDF/Image)", type=["pdf", "png", "jpg", "jpeg"])

    # Initialize session state
    if "extract_triggered" not in st.session_state:
        st.session_state["extract_triggered"] = False

    json_data = None

    # Show extract button only if file is uploaded
    if uploaded_file:
        # Centered extract button using Streamlit's native button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("Extract Invoice Data", key="extract_btn", help="Click to extract invoice fields", width='stretch'):
                st.session_state["extract_triggered"] = True

    # Only run extraction if file is uploaded and button is pressed
    if uploaded_file and st.session_state.get("extract_triggered", False):
        temp_path = f"temp_{uploaded_file.name}"
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            with st.spinner("Extracting fields..."):
                try:
                    result = extract_structured_data_dynamic(temp_path)
                    json_data = json.loads(result)
                    st.success("Extraction complete!")
                except Exception as e:
                    st.error(f"Error during extraction: {str(e)}")
                    json_data = None
                
                    # Clean up temp file
                    

        # Reset the trigger after processing
        st.session_state["extract_triggered"] = False

        # Display results
        if json_data:
            col1, col2 = st.columns([1, 1])
            with col1:
                if uploaded_file.type == "application/pdf":
                    pdf_viewer(
                        temp_path,
                        width=600,
                        height=600,
                        zoom_level=1.0,
                        viewer_align="center",
                        show_page_separator=True
                    )
                else:
                    image = Image.open(uploaded_file)
                    st.image(image, caption="Invoice Preview")
            with col2:
                with st.expander("📄 JSON Preview", expanded=True):
                    st.json(json_data)
                st.download_button(
                    label="Download JSON",
                    data=json.dumps(json_data, indent=4),
                    file_name="extracted_invoice.json",
                    mime="application/json",
                    width='stretch'
                )
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)
    else:
        if not uploaded_file:
            st.info("Upload a PDF or image to get started.")

elif selected == "View as Table":
    
    st.markdown("### 📊 Table View")
    st.info("Upload the JSON file that you downloaded from the 'Extract Invoice' tab to view it as a table.")

    json_file = st.file_uploader("Upload JSON File", type=[
                                 "json"], key="json_uploader")

    if json_file:
        try:
            # Read and parse JSON file
            json_content = json.load(json_file)

            # Convert to DataFrame
            df = json_to_dataframe(json_content)

            st.markdown("### 📋 Invoice Data Table")

            # Display the table
            st.dataframe(df, width='stretch', height=400)

            # Download buttons
            col1, col2 = st.columns(2)

            with col1:
                csv_data = df.to_csv(index=False)
                st.download_button(
                    label="📥 Download as CSV",
                    data=csv_data,
                    file_name="invoice_data.csv",
                    mime="text/csv",
                    width='stretch'
                )

            with col2:
                excel_buffer = pd.ExcelWriter('temp.xlsx', engine='xlsxwriter')
                df.to_excel(excel_buffer, index=False,
                            sheet_name='Invoice Data')
                excel_buffer.close()

                with open('temp.xlsx', 'rb') as f:
                    excel_data = f.read()

                st.download_button(
                    label="📥 Download as Excel",
                    data=excel_data,
                    file_name="invoice_data.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    width='stretch'
                )

                # Clean up temp file
                if os.path.exists('temp.xlsx'):
                    os.remove('temp.xlsx')

            # Show data summary
            with st.expander("📈 Data Summary", expanded=False):
                st.write(f"**Total Fields:** {len(df)}")
                st.write(f"**Columns:** {', '.join(df.columns)}")

                # Show data types
                st.write("**Data Types:**")
                for col in df.columns:
                    unique_values = df[col].nunique()
                    st.write(f"- {col}: {unique_values} unique values")

        except json.JSONDecodeError:
            st.error("Invalid JSON file. Please upload a valid JSON file.")
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")
    else:
        with st.expander("ℹ️ How to Use This Feature", expanded=False):
            st.markdown("""
            1. Go to the 'Extract Invoice' tab
            2. Upload and extract your invoice data
            3. Download the JSON file
            4. Come back here and upload that JSON file
            5. View your data in table format and download as CSV or Excel
            """)
