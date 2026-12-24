from io import BytesIO
import pytesseract
from PIL import Image
import pdf2image


def extract_clean_text(fileBytes, fileName):
    try :
        if fileName.endswith('.pdf'):
            text = ""
            images = pdf2image.convert_from_path(BytesIO(fileBytes))
            for i in range(len(images)):
                text += pytesseract.image_to_string(images[i])
            return text

        elif fileName.endswith(('img', 'jpeg', 'jpg', 'png')):
            img = Image.open(BytesIO(fileBytes))
            text = pytesseract.image_to_string(img)

            return text

        else :
            print("Something wrong in fetching the file !!!")
    except Exception as e:
        print(f"Error : {e}")




# Demo Files

# pdfInput = r"D:\HIMANSHU\Desktop\RD\Projects\REBUILD\AI Data Parser REBUILD\backend\dataset\batch1-0001.pdf"
# imgInput = r"D:\HIMANSHU\Desktop\RD\Projects\REBUILD\AI Data Parser REBUILD\backend\dataset\batch1_1\batch1-0002.jpg"

# with open(imgInput, 'rb') as f:
#     fileBytes = f.read()

# result = extract_clean_text(fileBytes, imgInput) 
# print(result)