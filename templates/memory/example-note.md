---
name: example-note
description: Bookings save to our own database first, since the old form lost some during an outage.
type: project
---

Since 2026-01-15 the booking form saves to our own database before it sends the email alert.

**Why:** the outside mail service was down for a day and the form still told people they were booked.

**How to apply:** any new form follows the same order: save, confirm, notify. Do not go back to email-only forms.
