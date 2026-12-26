# Discovery — Dellivery NDR Rescue

## Users and current process
Customer: receives a failed-delivery message and wants a convenient reattempt or a clear opt-out. Courier: needs a usable address and confirmed slot. Operations agent: reviews exceptions and takes over conversations. Today, a failed attempt is recorded in the transport management system (TMS); an agent contacts the customer, collects details, updates the shipment and schedules a reattempt. Unanswered or refused deliveries may return to origin (RTO). This is an assumed workflow to validate with operations, not a measured field study.

## Proposed scope
A WhatsApp-style simulator contacts customers for four NDR reasons: unavailable, address issue, payment clarification and refusal. English, Hindi and Tamil flows collect and confirm structured details. The local TMS adapter supports pagination, throttling, retries and idempotent writes. An operations console shows filters, history, one reminder, human takeover and outcome metrics. STOP opts out. The system does not promise refunds or discounts.

## Success measures
RTO rate = shipments returned to origin / eligible failed shipments, measured after the delivery window closes. Reattempt success = delivered on reattempt / shipments actually reattempted. Track contact, confirmed resolutions and time to resolution as leading indicators; a confirmed request is NOT proof of delivery. Demo rescued % is resolved / contacted, not actual delivered rate. Compare with a baseline cohort before claiming improvement. Track cost per confirmed rescue = total messaging + model + operator costs / confirmed resolutions, with assumptions stated.

## Non-scope and risks
No live WhatsApp or carrier credentials, actual delivery proof, payments, refunds, production authentication or automatic routing. Demo uses synthetic shipments and a local TMS. Risks: incorrect slot interpretation, incomplete addresses, language ambiguity, duplicate writes, privacy leakage and opt-out violations. Require confirmation, PIN format checks, idempotency, masked logs and human escalation. Production requires authenticated APIs, access control, encrypted storage, retention policy, verified PIN/address lookup, approved templates and consent.
