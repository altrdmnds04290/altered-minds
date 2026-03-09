# HighVibe API Specification

## Health
- `GET /health`
  - Response: `{ "status": "ok", "environment": "development" }`

## Authentication
- `POST /auth/login`
  - Request: `{ "email": "user@example.com" }`
  - Response: `{ "access_token": "demo-token-for-user@example.com", "token_type": "bearer" }`

## Profiles
- `GET /profiles/`
  - Returns sample profiles for prototyping the frontend.

## Matches
- `GET /matches/`
  - Returns static compatibility data.

## Messages
- `GET /messages/{match_id}`
  - Returns conversation history for a match.

## Events
- `GET /events/`
  - Returns curated event experiences.

## Stripe Checkout
- `POST /checkout/{tier}`
  - Creates a placeholder checkout session.

## SoulMirror Sync
- `GET /soulmirror/sync`
  - Calculates a pseudo-random sync score.

## AI Suggestions
- `GET /ai/suggestions?prompt=`
  - Calls the RAG service and falls back to demo data when offline.
