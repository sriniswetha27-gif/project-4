import os

import streamlit as st
from dotenv import load_dotenv

from code_reviewer import SUPPORTED_EXTENSIONS, review_code


load_dotenv()

st.set_page_config(
    page_title="Intelligent Code Reviewer & Explainer",
    page_icon="🧑‍💻",
    layout="wide",
)


def main() -> None:
    st.title("Intelligent Code Reviewer & Explainer")
    st.caption("Upload code, find bugs, get a plain-language explanation, and receive optimized code.")

    uploaded_file = st.file_uploader(
        "Upload a code file",
        type=[extension.replace(".", "") for extension in SUPPORTED_EXTENSIONS],
    )

    model = st.sidebar.text_input(
        "Model",
        value=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
    )

    temperature = st.sidebar.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.1,
    )

    if uploaded_file:
        file_name = uploaded_file.name
        extension = os.path.splitext(file_name)[1].lower()
        code_text = uploaded_file.getvalue().decode("utf-8", errors="replace")

        st.subheader("Input Code")
        st.code(code_text, language=extension.replace(".", ""))

        if st.button("Review code", type="primary", use_container_width=True):
            if not os.getenv("OPENAI_API_KEY"):
                st.error("Missing OPENAI_API_KEY. Add it to your .env file first.")
                return

            with st.spinner("Reviewing code..."):
                try:
                    review = review_code(
                        file_name=file_name,
                        code_text=code_text,
                        model=model,
                        temperature=temperature,
                    )
                except Exception as exc:
                    st.error(f"Code review failed: {exc}")
                    return

            st.subheader("AI Review")
            st.markdown(review)
    else:
        st.info("Upload a `.py`, `.js`, or `.java` file to begin.")


if __name__ == "__main__":
    main()
