# Dellivery NDR Rescue — System Architecture

## 1. Architecture Overview

Dellivery NDR Rescue is a multilingual failed-delivery
recovery prototype designed to support logistics
operations and reduce Return-to-Origin (RTO) shipments.

The system combines a WhatsApp-style customer simulator,
a Python conversation engine, a local Transportation
Management System (TMS) adapter and an operations
control tower.

The prototype uses synthetic data and does not connect
to real WhatsApp or carrier APIs.

## 2. System Architecture Diagram

```mermaid
flowchart TD
    A[Customer Simulator] --> B[Python HTTP API]
    B --> C[Conversation State Machine]
    C --> D[Local TMS Adapter]
    D --> E[(SQLite Database)]
    E --> F[Operations Control Tower]
    F --> B
    G[Operator] --> F
```

## 3. System Components

### Customer Simulator

- WhatsApp-style conversation interface
- English, Hindi and Tamil support
- Delivery rescheduling
- Address correction
- Payment preference handling
- Customer consent and STOP handling
- Optional browser speech support

### Python HTTP API

- Processes customer and operator requests
- Coordinates conversation workflows
- Communicates with the local TMS adapter
- Returns shipment and conversation information

### Conversation State Machine

The conversation engine follows a structured workflow:

Contact → Collect → Confirm → Resolve

Separate paths handle:

- Customer refusal
- STOP requests
- Operator takeover
- Manual reminders

The engine uses predefined rules rather than an
external LLM or paid AI API.

### Local TMS Adapter

The TMS adapter provides:

- Shipment retrieval
- Pagination
- Rate limiting
- Retry with exponential backoff
- Idempotent write-backs
- Duplicate request prevention

Idempotency keys are generated using the shipment,
action and payload. A unique database key prevents
duplicate writes.

The adapter can be replaced with a real carrier
integration when the official API contract and
credentials become available.

### SQLite Database

SQLite stores local application state and supports
persistent shipment and conversation records.

### Operations Control Tower

The operations console provides:

- Shipment queue
- Search and status filters
- Reason-based filtering
- Conversation history
- Operator takeover
- Resolution tracking
- Outcome analytics
- Shipment event timelines

## 4. Data Model

| Data | Purpose |
|---|---|
| Shipments | Shipment information, reason and status |
| Conversations | Customer interaction history |
| Events | Shipment activity and resolution timeline |
| Writes | Idempotent TMS write-back records |

## 5. Customer Recovery Workflow

```mermaid
flowchart TD
    A[Failed Delivery] --> B[Contact Customer]
    B --> C{Customer Response}
    C -->|Unavailable| D[Collect Preferred Slot]
    C -->|Address Issue| E[Collect Corrected Address]
    C -->|Payment Issue| F[Collect Payment Preference]
    C -->|Refusal| G[Record Refusal]
    C -->|STOP| H[Stop Contact]
    D --> I[Customer Confirmation]
    E --> I
    F --> I
    I --> J[Record Resolution Request]
    J --> K[Update Operations Dashboard]
    G --> K
    H --> K
```

## 6. Reliability and Duplicate Prevention

The local TMS adapter implements:

- Pagination for shipment retrieval
- Request throttling
- Retry for transient connection errors
- Exponential backoff
- Unique idempotency keys
- Duplicate write prevention

A confirmed resolution means that a customer
request was recorded successfully. It does not
mean that the parcel was physically delivered.

## 7. Privacy and Responsible Handling

- Synthetic customer data only.
- Address details are masked in conversation history.
- Structured address data is retained locally
  for simulated writeback.
- STOP requests are respected.
- One manual reminder is permitted per
  contacted shipment.
- No automatic outbound messages.
- No refund or discount promises.

The prototype does not implement production-grade
authentication or privacy controls.

## 8. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python standard library |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| TMS | Local adapter |
| Conversation Engine | Rule-based state machine |
| Testing | Python unittest |
| Deployment | Render |

## 9. Design Decisions

### Python Standard Library

Reduces external dependencies and simplifies
installation and local execution.

### SQLite

Provides lightweight local persistence without
requiring a separate database server.

### Rule-Based Conversations

Provides predictable and testable recovery
workflows without requiring a paid AI API.

### Adapter-Based Integration

Separates business logic from the carrier
integration layer, allowing future replacement
with an official TMS API.

## 10. Evaluation and Metrics

The synthetic evaluation runs 300 scripted
conversations.

- Confirmed requests: 195
- Confirmed request rate: 65%

The dashboard tracks confirmed resolutions,
contacted shipments and resolution time.

These metrics represent simulated recovery
requests, not verified delivery completion.

Actual RTO reduction requires real carrier
integration and field validation.

## 11. Current Limitations

- WhatsApp messaging is simulated.
- The TMS uses synthetic shipment data.
- PIN validation checks six-digit format only.
- Geographic address validity is not verified.
- Slot parsing supports common date and
  time expressions.
- Ambiguous input is reprompted.
- Browser speech availability depends on
  permissions and installed voices.
- Browser speech services may process audio
  externally.
- No external LLM is used.
- Production authentication is not implemented.
- Hosted database persistence depends on
  deployment storage configuration.

## 12. Future Production Architecture

Future improvements include:

- Official WhatsApp Business API integration
- Live carrier TMS integration
- Production authentication and access control
- Durable cloud database
- Production HTTP server
- Real-time delivery outcome tracking
- Improved multilingual intent recognition
- Field-based RTO reduction measurement

## 13. Deployment

Live demonstration:

https://dellivery-ndr-rescue-l06i.onrender.com/

The hosted prototype is intended for synthetic
demonstration and evaluation only.

Production deployment requires additional
authentication, privacy controls, secure
infrastructure and durable storage.
