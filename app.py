import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="Project Hours Dashboard", layout="wide")

st.title("📊 Project Hours Dashboard 2025")
st.markdown("Upload your Excel file to calculate monthly project hours.")

uploaded_file = st.file_uploader("📂 Upload Excel file (.xlsx)", type=["xlsx"])

if uploaded_file is not None:
    try:
        df = pd.read_excel(uploaded_file)

        required_columns = {"Date", "Project", "Hours"}
        if not required_columns.issubset(df.columns):
            st.error("Excel must contain columns: Date, Project, Hours")
            st.stop()

        df["Date"] = pd.to_datetime(df["Date"])
        df["Month"] = df["Date"].dt.to_period("M").astype(str)

        summary = (
            df.groupby(["Month", "Project"])["Hours"]
            .sum()
            .reset_index()
        )

        pivot = summary.pivot(index="Month", columns="Project", values="Hours")

        st.success("✅ Calculation completed!")
        st.subheader("📋 Monthly Summary")
        st.dataframe(pivot)

        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            pivot.to_excel(writer, sheet_name="Monthly Report")

        st.download_button(
            label="📥 Download Monthly Report",
            data=output.getvalue(),
            file_name="monthly_project_hours.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    except Exception as e:
        st.error(f"Error processing file: {e}")
else:
    st.info("👆 Please upload an Excel file to begin.")
