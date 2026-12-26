# Dellivery NDR Rescue

### Multilingual Failed-Delivery Recovery Platform

A Forward Deployed Engineering prototype designed to reduce
Return-to-Origin (RTO) shipments through WhatsApp-style
customer conversations and an operations control tower.

---

## Live Demo

https://dellivery-ndr-rescue-l06i.onrender.com/

## GitHub Repository

https://github.com/faraaz-13/Dellivery-NDR-Rescue

---

## 1. Problem Statement

Failed deliveries increase logistics costs, delay customer
orders and create additional work for operations teams.

Common reasons include:

- Customer unavailable
- Incorrect or incomplete address
- Payment-related issues
- Customer refusal

Traditional manual follow-ups can be slow and difficult
to track.

## 2. Proposed Solution

Dellivery NDR Rescue provides a multilingual customer
recovery workflow that helps operations teams resolve
failed-delivery cases.

The prototype supports customer conversations, delivery
rescheduling, address correction, operator intervention
and shipment outcome tracking.

The system uses simulated WhatsApp conversations and
a local Transportation Management System (TMS) adapter.

---

## 3. Key Features

- Multilingual conversations in English, Hindi and Tamil
- Delivery rescheduling with customer confirmation
- Address correction and six-digit PIN validation
- Payment preference handling
- Customer consent and STOP handling
- Operator takeover and manual resolution
- Shipment search and status filtering
- Operations dashboard and outcome analytics
- Shipment-level event timelines
- TMS pagination, retries and idempotent write-backs
- Optional browser-based voice interaction

---

## 4. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| TMS Integration | Local TMS Adapter |
| Conversation Engine | Rule-based multilingual workflow |
| Testing | Python unittest |
| Deployment | Render |

No external Python packages or paid APIs are required
for the local demonstration.

---

## 5. System Architecture

Customer
   |
WhatsApp-Style Conversation Interface
   |
Python Conversation Engine
   |
TMS Adapter
   |
SQLite Database
   |
Operations Control Tower

Detailed architecture:

- [Architecture Documentation](architecture.md)
- [Additional Architecture Notes](docs/architecture.md)

---

## 6. Mandatory Requirements

| Requirement | Implementation |
|---|---|
| M1 - Discovery | Users, process, metrics, scope and risks |
| M2 - TMS Integration | Pagination, retries, throttling and idempotent writes |
| M3 - Customer Conversations | Multilingual, reason-specific recovery flows |
| M4 - Event Tracking | SQLite persistence and shipment timelines |
| M5 - Operations Console | Dashboard, filters, chat and operator controls |
| M6 - Responsible Handling | STOP handling, masked event text and controlled responses |

Discovery document: [docs/discovery.md](docs/discovery.md)

---

## 7. Customer Recovery Workflow

### Customer Unavailable

1. Contact the customer.
2. Request a preferred delivery date and time.
3. Validate the requested slot.
4. Ask for confirmation.
5. Record the confirmed rescheduling request.

### Address Correction

1. Request the corrected address.
2. Validate the PIN format.
3. Request confirmation.
4. Record the updated address.

### Payment Issues

1. Identify the payment-related issue.
2. Request the customer's payment preference.
3. Record the customer's response.

### Customer Refusal

1. Identify the refusal.
2. Respect the customer's decision.
3. Offer operator assistance when requested.

---

## 8. Operations Control Tower

The dashboard provides:

- Shipment queue
- Search and status filters
- Reason-based filtering
- Customer conversation history
- Operator takeover
- Shipment resolution timeline
- Outcome analytics
- Recovery performance metrics

The demonstration starts with 12 synthetic shipments.

---

## 9. Evaluation

The synthetic evaluation runs 300 scripted conversations.

Reported result:

- Total scripted conversations: 300
- Confirmed requests: 195
- Confirmed request rate: 65%

These results represent simulated request confirmations,
not verified successful deliveries.

The illustrative cost assumption of INR 1 per contact
is not a provider quotation or measured production cost.

Actual RTO reduction requires real carrier integration
and field validation.

Run the evaluation:

```powershell
python tests/evaluate.py
```

---

## 10. Run Locally

### Prerequisites

- Python 3.10 or newer

### Installation

Clone the repository:

```powershell
git clone https://github.com/faraaz-13/Dellivery-NDR-Rescue.git
```

Open the project directory:

```powershell
cd Dellivery-NDR-Rescue
```

Start the application:

```powershell
python app.py
```

Open in your browser:

http://localhost:8000

No additional package installation is required.

---

## 11. Demo Instructions

1. Open the application.
2. Select a synthetic shipment.
3. Choose English, Hindi or Tamil.
4. Click Contact Customer.
5. Enter a customer response.
6. Confirm the proposed resolution.
7. Review the shipment timeline.
8. Observe the updated dashboard metrics.

Example English response:

`tomorrow morning 10 am`

Confirmation:

`yes`

Example Hindi response:

`परसों सुबह 10 बजे`

Confirmation:

`हाँ`

Additional scenarios:

- Address correction
- Payment preference
- Customer refusal
- STOP request
- Operator takeover
- Reminder handling

Use synthetic customer information only.

---

## 12. Testing

Run automated tests:

```powershell
python -m unittest discover -s tests -v
```

Run synthetic evaluation:

```powershell
python tests/evaluate.py
```

Test files are available in the `tests` directory.

---

## 13. Project Structure

```text
Dellivery-NDR-Rescue/
|
|-- app.py
|-- README.md
|-- architecture.md
|-- Procfile
|-- .gitignore
|
|-- docs/
|   |-- discovery.md
|   |-- architecture.md
|   |-- walkthrough.md
|
|-- static/
|   |-- index.html
|
|-- tests/
```

---

## 14. Documentation

- [Discovery Note](docs/discovery.md)
- [Architecture](architecture.md)
- [Technical Architecture](docs/architecture.md)
- [20-Minute Walkthrough](docs/walkthrough.md)

---

## 15. Deployment

The hosted demonstration is available at:

https://dellivery-ndr-rescue-l06i.onrender.com/

Environment variables:

| Variable | Purpose |
|---|---|
| HOST | Server binding address |
| PORT | Hosting platform port |
| DB_PATH | SQLite database location |

Start command:

```bash
python app.py
```

---

## 16. Current Limitations

- WhatsApp conversations are simulated.
- The TMS adapter uses synthetic shipment data.
- Real carrier API credentials are not connected.
- Delivery completion is not verified.
- The conversation engine uses predefined logic.
- Production authentication and privacy controls
  require further implementation.
- Hosted database persistence depends on the
  deployment storage configuration.

This prototype is intended for synthetic demonstration
and evaluation, not production customer data.

---

## 17. Future Improvements

- Real WhatsApp Business API integration
- Live carrier TMS integration
- Improved multilingual intent recognition
- Production authentication and access control
- Durable cloud database
- Real-time delivery outcome tracking
- Field-based RTO reduction measurement

---

## 18. AI Tool Usage

AI-assisted development was used during the project
for implementation support, documentation, debugging
and prototype refinement.

The final prototype uses a rule-based conversation
engine and does not require a paid AI API.

---

## 19. Project Information

**Project:** Dellivery NDR Rescue

**Track:** Forward Deployed Engineering

**Domain:** Logistics and Delivery Operations

**Development:** Solo Hackathon Project

**Status:** Working Demonstration Prototype

---

## 20. Project Objective

To demonstrate how multilingual customer engagement,
structured recovery workflows and operational visibility
can help reduce failed-delivery resolution effort and
support future RTO reduction.
