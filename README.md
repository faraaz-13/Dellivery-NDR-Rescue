
# 🚚 Dellivery NDR Rescue

**Save failed deliveries through WhatsApp-style conversational recovery.**

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Frontend](https://img.shields.io/badge/Frontend-HTML%20CSS%20JavaScript-orange)
![Status](https://img.shields.io/badge/Status-Prototype-green)
![Hackathon](https://img.shields.io/badge/Hackathon-Round%202-red)

## 📌 Project Overview

Dellivery NDR Rescue is a conversational delivery recovery platform designed to reduce failed deliveries and Return to Origin (RTO) through customer-friendly communication.

The prototype connects a WhatsApp-style conversational assistant with a simulated Transportation Management System (TMS), allowing customers to resolve delivery issues before shipments are returned.

## 🎯 Problem Statement

Failed deliveries result in:

- Increased RTO rates
- Higher logistics costs
- Repeated delivery attempts
- Poor customer experience
- Communication gaps between customers and logistics teams

## 💡 Our Solution

Dellivery NDR Rescue enables customers to:

- Reschedule deliveries
- Correct delivery addresses
- Confirm delivery availability
- Communicate in multiple languages
- Confirm recovery requests

Operations teams can monitor shipment recovery through a centralized dashboard.

## ✨ Key Features

- WhatsApp-style conversational simulator
- Multilingual communication
- NDR recovery workflow
- Delivery rescheduling
- Address correction
- Shipment management dashboard
- TMS integration simulation
- Retry and backoff handling
- Rate limiting
- Pagination
- Idempotent write-backs
- Duplicate rescheduling prevention
- Shipment activity timeline
- Recovery metrics

## 🏗️ System Architecture

```text
Customer
   |
   v
WhatsApp-Style Interface
   |
   v
Conversational Assistant
   |
   v
NDR Recovery Engine
   |
   v
Python Backend
   |
   v
Simulated TMS
   |
   v
Operations Dashboard
```

## 🔄 Recovery Workflow

1. A delivery attempt fails.
2. The shipment enters the NDR recovery queue.
3. The customer communicates through the WhatsApp-style interface.
4. The assistant identifies the delivery issue.
5. The customer provides updated delivery information.
6. The system requests confirmation.
7. The confirmed request is processed.
8. The simulated TMS is updated.
9. Recovery activity appears on the dashboard.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Backend | Python |
| Frontend | HTML5 |
| Styling | CSS3 |
| Client Logic | JavaScript |
| Communication | WhatsApp-style Simulator |
| Integration | Simulated TMS |
| Version Control | GitHub |

## 📊 Success Metrics

The system focuses on:

- Return to Origin (RTO) rate
- Reattempt success rate
- Customer response rate
- NDR resolution rate
- Recovered shipments
- Pending recovery requests

### RTO Rate

RTO Rate = (Returned Shipments / Total Shipments) × 100

### Reattempt Success Rate

Reattempt Success Rate = (Successful Reattempts / Total Reattempts) × 100

## 🚀 How to Run Locally

### Prerequisites

- Python 3.10 or later
- Web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/faraaz-13/Dellivery-NDR-Rescue.git
```

### Step 2: Open the Project

```bash
cd Dellivery-NDR-Rescue
```

### Step 3: Start the Application

```bash
python app.py
```

### Step 4: Open the Dashboard

Visit:

http://localhost:8000

## 🧪 Demo Scenario

### Delivery Rescheduling

1. Select a failed shipment.
2. Open the WhatsApp-style simulator.
3. Request a new delivery date.
4. Provide the preferred delivery time.
5. Confirm the request.
6. Verify the updated shipment status.
7. Review the activity timeline.

### Example Conversation

**Customer:** I am not available today. Please deliver tomorrow morning.

**Assistant:** Please confirm your preferred delivery date and time.

**Customer:** Yes, confirm.

**Assistant:** Your delivery rescheduling request has been recorded.

## 🔐 Reliability and Data Handling

The prototype is designed to support:

- Retry and backoff handling
- Rate-limited requests
- Paginated shipment retrieval
- Idempotent write-backs
- Duplicate request prevention
- Customer confirmation
- Input validation

## 📋 Project Scope

### Included

- NDR recovery workflow
- Customer conversation simulation
- Shipment monitoring
- Delivery rescheduling
- Address correction
- TMS integration simulation
- Recovery metrics

### Future Scope

- Real WhatsApp Business API integration
- Production TMS integration
- Live delivery tracking
- Advanced NDR prediction
- Regional language expansion
- Automated delivery risk scoring
- Production-grade analytics

## ⚠️ Prototype Limitations

This is a hackathon prototype.

WhatsApp communication and TMS operations are simulated. The application does not currently send real WhatsApp messages or modify production logistics systems.

Shipment data is intended for demonstration purposes.

## 🏆 Hackathon Submission

- **Project:** Dellivery NDR Rescue
- **Round:** Round 2
- **Track:** Forward Deployed Engineer
- **Domain:** Logistics, Conversational AI and Delivery Automation
- **Development:** Solo Project

## 🎥 Live Demo

Deployment in progress.

## 👩‍💻 Author

**SHAIK ZAIBA FARAAZ**

B.Tech – Electronics and Communication Engineering

VEMU Institute of Technology (Autonomous)

ECE '28

GitHub: [faraaz-13](https://github.com/faraaz-13)

Repository: [Dellivery NDR Rescue](https://github.com/faraaz-13/Dellivery-NDR-Rescue)

## 📄 Conclusion

Dellivery NDR Rescue demonstrates how conversational automation and logistics integration can improve failed delivery recovery, reduce operational friction and create a better customer experience.
