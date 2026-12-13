# Business Email Setup

- [ ] Domain bought, two-factor login on at the registrar
- [ ] MX records set to the values from your mail provider
- [ ] One SPF record that covers every service that sends for you
- [ ] DKIM on in each service, each public key published in DNS
- [ ] DMARC published at `p=none` with a reporting address
- [ ] Test sent to a Gmail account. "Show original" says PASS for SPF, DKIM, and DMARC
- [ ] Marketing mail uses its own subdomain and an opt-in list
- [ ] Marketing mail has a postal address, a clear ad notice, and a working unsubscribe link
- [ ] Reminder set for 30 days from now to read DMARC reports and move to `p=quarantine`
