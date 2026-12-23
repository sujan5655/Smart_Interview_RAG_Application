
import fitz


def extract_text(filename, content):

    if filename.endswith(".pdf"):

        pdf = fitz.open(
            stream=content,
            filetype="pdf"
        )

        text = ""

        for page in pdf:
            text += page.get_text()

        pdf.close()

        return text

    elif filename.endswith(".txt"):

        return content.decode("utf-8-sig")

    else:
        raise ValueError("Only PDF and TXT files are allowed")
