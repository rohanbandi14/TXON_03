\# Hera Image Intelligence 🔍



An AI-powered Image Description and OCR Reader application developed as part of the \*\*TXON AI Engineer Internship – Task 03\*\*.



Hera allows users to upload images, extract visible text, and generate detailed descriptions of image content using AI.



\## Features



\- \*\*Image Upload:\*\* Upload JPG, JPEG and PNG images.

\- \*\*Image Preview:\*\* View the uploaded image before analysis.

\- \*\*Text Extraction (OCR):\*\* Extract visible text using EasyOCR.

\- \*\*AI Image Description:\*\* Generate detailed descriptions using Google Gemini.

\- \*\*Side-by-Side Interface:\*\* View the image and analysis results together.

\- \*\*Separate Results Tabs:\*\* View extracted text and AI descriptions independently.

\- \*\*Download Report:\*\* Export analysis results as a text file.

\- \*\*Clear and Reset:\*\* Clear the uploaded image and previous results.

\- \*\*Image Validation:\*\* Handle invalid image uploads and prevent stale results from appearing.



\## Technologies Used



\- Python

\- Streamlit

\- EasyOCR

\- Google Gemini API

\- Pillow (PIL)

\- NumPy

\- Python-dotenv



\## Project Structure



```text

TXON\_03/

│

├── app.py

├── requirements.txt

├── README.md

├── .gitignore

├── .env

└── venv/

```



\*\*Note:\*\* The `.env` file and `venv/` directory are excluded from GitHub.



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/rohanbandi14/TXON\_03.git

cd TXON\_03

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the virtual environment



Windows:



```bash

venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Configure the Gemini API key



Create a `.env` file in the project directory and add:



```env

GEMINI\_API\_KEY=your\_gemini\_api\_key

```



Replace `your\_gemini\_api\_key` with your own API key.



Keep the API key private. Do not upload the `.env` file to GitHub.



\### 6. Run the application



```bash

streamlit run app.py

```



The application will open in your web browser.



\## How It Works



1\. The user uploads an image through the Streamlit interface.

2\. Pillow loads and processes the image.

3\. EasyOCR detects and extracts visible text.

4\. Google Gemini analyzes the image and generates a natural-language description.

5\. The application displays both results in separate tabs.

6\. Users can download the analysis report or clear the current image and results.



\## AI Model



\*\*Google Gemini:\*\* `gemini-3.5-flash-lite`



\*\*OCR Engine:\*\* EasyOCR



\## Internship Information



\*\*Program:\*\* TXON AI Engineer Internship  

\*\*Level:\*\* Beginner Track  

\*\*Task:\*\* 03 – Image Description \& OCR Reader App



\## Author



\*\*Rohan Bandi\*\*



GitHub: \[rohanbandi14](https://github.com/rohanbandi14)



\---



\*Developed as part of the TXON AI Engineer Internship Program.\*

