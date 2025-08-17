# AI-Notes-Summarizer

## Overview

AI-Notes-Summarizer is a full-stack web application designed to streamline meeting notes management. It leverages AI to generate structured summaries from meeting transcripts and provides seamless sharing via email. The frontend is purposefully minimal, focusing on workflow and user inputs.

## Features

- **Transcript Input**: Paste or upload meeting transcripts as `.txt` files.
- **Custom Instruction-Based AI Summarization**: Users can specify instructions for how the summary should be generated.
- **Editable Summaries**: AI-generated summaries can be tweaked before sharing.
- **Email Sharing**: Send summaries to multiple recipients directly from the web app.
- **Error Handling**: Robust validation for large inputs and email addresses.

## Directory Structure

```
AI-Notes-Summarizer/
├── .git/
├── outputs/
├── templates/
│   └── index.html
├── .env
├── AI-Meeting-Notes-Summarizer.docx
├── app.py
├── README.md
├── requirements.txt
├── sample.txt
```

## Tech Stack

- **Frontend**: HTML, CSS (basic, focused on functionality)
- **Backend**: Python (Flask)
- **AI Model**: Gemini API (Google Generative AI, easily swappable)
- **Email Service**: SMTP (Gmail, using SSL and app passwords)
- **Config**: `.env` for sensitive keys and credentials

## Workflow

1. **Upload Transcript**: Users can upload a `.txt` file or paste transcript text.
2. **Custom Instructions**: Enter custom summarization instructions.
3. **Generate Summary**: AI processes transcript as per instructions.
4. **Edit Summary**: User can edit or refine the summary.
5. **Email Summary**: Enter recipient emails and subject; click to send.

## Key Features

- Transcript input (paste/upload .txt)
- Custom instruction-based AI summarization
- Editable summaries
- Email sharing (multiple recipients)
- Error handling for large inputs, invalid emails

## Challenges & Solutions

- **Gmail SMTP Errors**: Solved by switching to SSL (465 port) and using Gmail App Passwords.
- **Large Transcripts**: Enforced input character limit of 200,000.
- **Custom Formatting**: Enforced dash-based bullet style using Gemini prompt management.

## Future Improvements

- Support for PDF/DOCX uploads
- User authentication
- Store summaries in an external database
- Slack/Teams integrations

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Jay-Ryali-11/AI-Notes-Summarizer.git
cd AI-Notes-Summarizer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Variables

Create a `.env` file with the following sample content:

```
GEMINI_API_KEY=your_gemini_api_key
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=465
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
FROM_NAME=AI Notes Bot
```

### 4. Run the Application

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

## Contributing

Please open issues or submit pull requests for enhancements and bugfixes.

## License

This project is licensed under the MIT License.

***