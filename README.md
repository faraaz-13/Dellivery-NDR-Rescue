# Dellivery NDR Rescue

A multilingual, WhatsApp-style failed-delivery rescue prototype with a local TMS and operations console. Built with Python standard library, SQLite and vanilla HTML/JavaScript. **Simulation only:** no real WhatsApp or carrier API is connected.

## Run on Windows
Install Python 3.10 or newer. Extract the ZIP, open PowerShell in the extracted `dellivery_rescue` folder, then run:

```powershell
python app.py
```

Open http://localhost:8000. No pip install or API key is required. Stop with Ctrl+C. State is stored in `rescue.db` beside the app. To reset the synthetic demo, stop the app and delete that file, then restart. Do not delete a database containing real data.

## Demo
1. Select a shipment, choose English, Hindi or Tamil, and click **Contact customer**.
2. For unavailable, send `tomorrow morning 10 am` or `परसों सुबह 10 बजे`. Confirm with `yes` or `हाँ`.
3. For address, send a synthetic address with a six-digit PIN and landmark, then confirm. For payment, send `prepaid` or `COD`. For refusal, decline or request an operator.
4. Try STOP on another shipment. Try one reminder, operator takeover and resolution. Review timeline and dashboard metrics.
5. Voice input/output is optional and browser-dependent. Use synthetic data only.

## Requirements and evidence
- M1: `docs/discovery.md` (scope, metrics, risks).
- M2: `TMS` in `app.py`: local adapter, pagination, throttling, retries and idempotent writes. Real API contract and credentials are not available.
- M3: `conversation`, `slot_parse`, `TEXT`: reason-specific multilingual flow and confirmation.
- M4: SQLite writes and per-shipment event timeline.
- M5: console in `static/index.html`: filters, chat, takeover and metrics.
- M6: masked event text, STOP, no refund/discount promises. Structured address data is retained locally; production privacy controls are not implemented.
- Bonus: browser voice, Hindi/Tamil, PIN format validation, synthetic evaluation in `tests/`.

## Tests
```powershell
python -m unittest discover -s tests -v
```

## Deployment
Local demo is the supported mode. For a private test deployment, set `PORT`, `HOST` and `DB_PATH` as environment variables. The built-in HTTP server and unauthenticated console are NOT production-ready; add authentication, TLS, a production server and durable storage before exposing it. Do not put real customer data or secrets in Git. A hosted URL must be deployed and verified by the submitter.

See `docs/architecture.md` and `docs/walkthrough.md`.

## Submission notes
The redesigned control tower includes searchable shipment queue, status/reason filters, outcome analytics, conversation bubbles and operator controls. The demo starts with 12 synthetic shipments on first run. The dashboard's average time to resolve is measured from shipment creation, not from first contact. Rescued % means confirmed resolutions divided by contacted shipments, not actual deliveries.

For a hosted demonstration, configure HOST=0.0.0.0 and PORT to the hosting platform's assigned port. Python standard library only; start command: `python app.py`. Use a persistent writable volume and set DB_PATH to a file on it if state must survive restarts. This unauthenticated prototype is for synthetic demonstration only, not production or real customer data. Verify the deployed URL and keep it available through the required review period. No deployment has been performed by this package.

Synthetic evaluation: `python tests/evaluate.py` runs 300 scripted conversations. Its ₹1/contact assumption is illustrative, not a provider quote or measured cost. It excludes labor, hosting and model costs. The 195/300 confirmed requests are not proof of delivery.
