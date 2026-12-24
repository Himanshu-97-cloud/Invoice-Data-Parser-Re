import json
from io import BytesIO
import pandas as pd
from ollama import chat
from .extract import extract_clean_text


def jsonExcelOutput(fileBytes, fileName):

    text = extract_clean_text(fileBytes, fileName)

    prompt = f'''
    Extract the following details from the invoice text provided below:

    - Invoice Number
    - Date
    - Seller Name
    - Client Name
    - Total Gross Worth

    Rules:
    1. Return ONLY valid JSON.
    2. Do NOT return any explanation, notes, labels, markdown, or extra text.
    3. Carefully extract the Total Gross Worth and distinguish correctly between decimal separators and thousand separators.
    4. The invoice text may contain one or more invoices.
    5. If only one invoice is found, return a single JSON object.
    6. If multiple invoices are found, return a JSON object with keys such as "invoice_1", "invoice_2", etc.
    7. If a value is not found, use null.
    8. Preserve values exactly as they appear in the invoice.

    Example output for a single invoice:

    [
    {{
        "Invoice Number": "",
        "Date": "",
        "Seller Name": "",
        "Client Name": "",
        "Total Gross Worth": ""
    }}
    ]

    Example output for multiple invoices:

    [
    {{
        "Invoice Number": "",
        "Date": "",
        "Seller Name": "",
        "Client Name": "",
        "Total Gross Worth": ""
    }},
    {{
        "Invoice Number": "",
        "Date": "",
        "Seller Name": "",
        "Client Name": "",
        "Total Gross Worth": ""
    }}
    ]

    Invoice Text: {text}
    '''

    messages = [{
        'role' : 'user',
        'content' : prompt
    },
    {
        'role' : 'system',
        'content' : 'You are an Invocie Data Parser AI, which extract the data from the messy text and organize them properly'
    }]

    try:
        response = chat(
            model = 'qwen2.5:7b',
            messages = messages
        )

        # print(response.message.content)

        jsonText = response.message.content

        resultJSON = json.loads(jsonText)
        # print(resultJSON)
        # print(type(resultJSON))

        df = pd.DataFrame(resultJSON)

        excelBuffer = BytesIO()
        df.to_excel(excelBuffer, index= False, engine='openpyxl')
        print("Excel File Created !!!")

        return excelBuffer.getvalue()

    except Exception as e:
        print(f"Error : {e}")
        raise

# Demo Files
# pdfInput = r"D:\HIMANSHU\Desktop\RD\Projects\REBUILD\AI Data Parser REBUILD\backend\dataset\batch1-0001.pdf"
# imgInput = r"D:\HIMANSHU\Desktop\RD\Projects\REBUILD\AI Data Parser REBUILD\backend\dataset\batch1_1\batch1-0002.jpg"

# with open(imgInput, 'rb') as f:
#     fileBytes = f.read()

# jsonExcelOutput(fileBytes, imgInput)