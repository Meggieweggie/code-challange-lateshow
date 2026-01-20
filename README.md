# Late Show API
Flask API for managing late-night talk show episodes, guests, and appearances.
## Setup
1. Install dependencies:
```bash
pip install -r requirements.txt
```
2. Seed the database:
```bash
python seed.py
```
3. Run the app:
```bash
python app.py
```
Or use: `./start.sh`
API runs on `http://localhost:5000`
## Endpoints
- `GET /episodes` - List all episodes
- `GET /episodes/<id>` - Get episode with appearances
- `GET /guests` - List all guests
- `POST /appearances` - Create new appearance
## Models
- **Episode**: date, number
- **Guest**: name, occupation
- **Appearance**: rating (1-5), links episode and guest
## Example Usage
```bash
# Get episodes
curl http://localhost:5000/episodes
# Create appearance
curl -X POST http://localhost:5000/appearances \
  -H "Content-Type: application/json" \
  -d '{"rating": 4, "episode_id": 1, "guest_id": 2}'
```
## Testing
Use the included Postman collection or run `python manual_test.py`