# Week 11 - Azure AI Services

## 1. Overview

This week covers Microsoft Azure AI Services and their applications in Computer Vision, Natural Language Processing, Speech AI, Language Understanding, Question Answering, and Knowledge Mining.

The practicals include local Python demonstrations and Azure SDK integration code.

## 2. Topics and Practical Implementations

### A. Azure AI Introduction
- Azure AI Services overview
- Azure AI Vision
- Azure AI Language
- Azure AI Speech
- Azure AI Search
- API authentication and environment variables
- Azure security practices

### B. Computer Vision
- Image analysis
- Image classification demonstration
- Object detection using Azure Vision SDK
- Image tags and captions

### C. Optical Character Recognition (OCR)
- Understanding OCR
- Extracting text from images
- Azure Vision integration code

### D. Natural Language Processing
- Text analysis
- Sentiment analysis
- Key phrase extraction
- Language detection

### E. Speech AI
- Speech to Text
- Text to Speech
- Speech Translation
- Azure Speech SDK integration

### F. Language Understanding
- Intent classification
- Greeting detection
- Booking and cancellation detection
- Support request detection
- General query classification
- Keyword-based intent matching

### G. Question Answering
- Knowledge-based question answering
- Question matching
- Answer retrieval
- Handling unsupported questions

### H. Knowledge Mining and Search
- Document indexing
- JSON-based document storage
- Keyword-based document search
- Match scoring
- Search result ranking

### I. Code Practice
- Intent detection
- Sentiment analysis
- Question answering
- Combined AI demonstrations

## 3. Technologies Used

- Python
- Regular Expressions
- JSON
- Collections
- Azure AI Vision SDK
- Azure AI Text Analytics SDK
- Azure Speech SDK
- Python Dotenv

## 4. Security Practices

1. Never hardcode API keys.
2. Never upload secrets to GitHub.
3. Store credentials in environment variables.
4. Use `.env` for local development.
5. Add `.env` to `.gitignore`.
6. Give access only to authorized users.
7. Rotate exposed credentials.

## 5. Local Demonstrations vs Azure Integration

Local demonstrations were developed and tested using Python.

Azure SDK integration code was also prepared for services requiring cloud credentials.

Actual Azure API execution requires:
- An Azure subscription and appropriate resource
- Service endpoint
- API key
- Correct service region where required

Azure cloud deployment and live API testing remain pending until resource configuration.

## 6. Learning Outcomes

After completing these practicals, students understand:

- Azure AI service categories
- Basic API authentication and security
- Image analysis and object detection
- OCR and text extraction
- Sentiment and key phrase analysis
- Language detection
- Speech recognition and synthesis
- Intent classification
- Question answering
- Document indexing and search

## 7. Project Status

- Local Python demonstrations: Completed
- Intent classification correction: Completed
- Key phrase extraction: Completed
- Language detection: Completed
- Document indexing and search: Completed
- Object detection SDK code: Created
- Speech integration code: Created
- Azure resource configuration: Pending
- Live cloud API testing: Pending

## 8. Conclusion

Week 11 provides practical experience with Azure AI concepts and Python-based demonstrations. The exercises establish a foundation for connecting real Azure AI services and building intelligent applications.
