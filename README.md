# Emotion Detection – IBM Watson NLP

A Flask web application that analyzes English text with IBM Watson NLP and returns five emotion scores (anger, disgust, fear, joy, sadness) plus the dominant emotion.

## Features
- IBM Watson NLP EmotionPredict integration
- Consistent formatted JSON response
- Flask web interface
- Empty-input and service-error handling
- Unit tests using mocked HTTP responses
- Pylint static analysis

## Requirements
- Python 3.10 or newer
- Internet access for the hosted Watson NLP endpoint

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run tests
```powershell
python -m unittest -v
```

## Run static analysis
```powershell
pylint --rcfile=.pylintrc server.py EmotionDetection\__init__.py EmotionDetection\emotion_detection.py test_emotion_detection.py
```

## Run the web application
```powershell
python server.py
```
Open http://127.0.0.1:5000 in your browser.

## API
`GET /emotionDetector?textToAnalyze=I%20am%20happy`

Successful response:
```json
{
  "anger": 0.01,
  "disgust": 0.02,
  "fear": 0.03,
  "joy": 0.90,
  "sadness": 0.04,
  "dominant_emotion": "joy"
}
```

An empty input returns HTTP 400 with an explanatory error. A failed Watson response returns HTTP 502.

## Screenshots for the course submission
Save genuine screenshots from your running application in the `screenshots/` folder:
- `6b_deployment_test.png` – application running and showing a successful analysis
- `7c_error_handling_interface.png` – interface showing the empty-input validation message

## Project structure
```text
EmotionDetection/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── screenshots/
├── test_emotion_detection.py
├── server.py
├── requirements.txt
└── README.md
```

## Service information
The project uses IBM Watson NLP's pre-trained English emotion model:
`emotion_aggregated-workflow_lang_en_stock`.

The hosted Skills Network endpoint is used for the course-style implementation. Network access and endpoint availability are required for live inference. Unit tests mock the service so they can run without a network connection.
