# API Overview

Base path: `/api/v1`

## Health

- `GET /health`

## Auth

- `POST /auth/register`
- `POST /auth/login`
- `GET /auth/me`

## Predictions

- `POST /predictions`
- `GET /predictions`
- `GET /predictions/{prediction_id}`

## Chat

- `POST /chat/sessions`
- `POST /chat/sessions/{session_id}/messages`

## Analytics

- `GET /analytics/summary`

## Prediction Payload

```json
{
  "age": 54,
  "sex": "male",
  "chest_pain_type": "atypical",
  "resting_bp": 138,
  "cholesterol": 242,
  "fasting_blood_sugar": false,
  "resting_ecg": "normal",
  "max_heart_rate": 151,
  "exercise_angina": false,
  "oldpeak": 1.2,
  "st_slope": "upsloping",
  "major_vessels": 1,
  "thalassemia": "normal"
}
```

