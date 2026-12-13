# Chapter 78: SMTP and Email That Arrives

SMTP is the Simple Mail Transfer Protocol. It is the set of rules mail servers use to hand messages to each other [1]. You can run a business for years without knowing that. You find out the day your invoices start landing in spam.

## How one email travels

1. You press send. Your mail app hands the message to your provider's outgoing server. This is called submission.
2. That server looks up the recipient's domain in DNS and finds its MX record, which names the server that accepts mail for that domain.
3. The two servers talk SMTP. The receiving one decides to accept, delay, or refuse the message.
4. If it accepts, filters decide between the inbox and spam.

Accepted does not mean seen. Most delivery trouble happens at step four.

## The ports

| Port | Used for | Use it? |
|---|---|---|
| 465 | Submission, encrypted from the first byte | Yes. The current standard recommends encrypted submission [2] |
| 587 | Submission, upgraded to encryption with STARTTLS | Yes, where 465 is not offered |
| 25 | Server to server | Not from your app. Many home and cloud networks block it |

If an app asks for SMTP settings, it wants four things: the server name, the port, a username, and a password. Use an app password or an API key made for that one app, never your main mailbox password.

## The three records that prove you are you

Anyone can type your address in the From line. These DNS records let the receiving server check.

**SPF** lists the servers allowed to send for your domain [3]. You get one SPF record per domain. Two records break it, so combine senders into one line.

**DKIM** signs each message with a private key. The public key sits in your DNS, so the receiver can confirm the message is yours and was not changed on the way [4].

**DMARC** ties the first two to the address people see, tells receivers what to do when a check fails, and sends you reports [5].

They look like this for a made-up domain:

```
example.com.                 TXT  "v=spf1 include:_spf.yourprovider.com -all"
key1._domainkey.example.com. TXT  "v=DKIM1; k=rsa; p=YOUR_PUBLIC_KEY"
_dmarc.example.com.          TXT  "v=DMARC1; p=none; rua=mailto:dmarc@example.com"
```

Start DMARC at `p=none` and read the reports for a few weeks. Once every real sender passes, move to `p=quarantine`, then `p=reject`. Jumping straight to reject is how people block their own invoices.

## What Gmail asks for

Google publishes its rules for anyone sending to Gmail accounts [6]. In short:

- Every sender needs SPF or DKIM, valid forward and reverse DNS, and an encrypted connection.
- Anyone sending more than 5,000 messages a day needs SPF, DKIM, and DMARC, plus one-click unsubscribe on marketing mail [7].
- Keep the spam rate shown in Postmaster Tools below 0.10%, and never let it reach 0.30%.

That last line is strict. Three complaints in a thousand emails is the ceiling, not the target.

## The law in the United States

The CAN-SPAM Act covers commercial email, including business to business. The FTC guide is short and worth reading in full [8]. The main duties:

- No false or misleading From lines, routing information, or subject lines.
- Say clearly that the message is an ad.
- Include a valid physical postal address.
- Include a clear way to opt out, and honor it within 10 business days.
- You stay responsible even when another company sends for you.

Other countries are stricter. Many require consent before the first message. Check the rules where the reader lives, not only where you do.

## Separate your mail by job

Run different kinds of mail through different names, so a problem with one does not drag down the rest.

| Kind | Example | Suggested setup |
|---|---|---|
| People to people | Client replies | Your main domain and normal mailbox |
| System mail | Receipts, password resets | A subdomain such as `mail.example.com` through a transactional service |
| Marketing | Newsletter | Another subdomain such as `news.example.com`, opt-in list only |

## Go slowly

Mail providers judge new senders by behavior. I once sent ten messages in two minutes from a mailbox that normally sends a handful a day. The provider flagged it as unusual activity. Nothing about the messages was wrong. The pace was.

After that I put in a fixed gap between sends, a hard stop the moment the provider returns an error, and a written record of every message sent. All three are cheap. Getting a blocked mailbox back is not.

## Setup checklist

1. Buy the domain and turn on two-factor login at the registrar.
2. Set the MX records your mail provider gives you.
3. Add one SPF record covering every service that sends for you.
4. Turn on DKIM in each of those services and publish each key.
5. Add DMARC at `p=none` with a reporting address.
6. Send a test to a Gmail account, open it, choose "Show original", and confirm SPF, DKIM, and DMARC all say PASS.
7. Put a reminder on the calendar to tighten DMARC in 30 days.

A copy is in `templates/checklists/email-setup.md`.

## Sources

1. RFC 5321, Simple Mail Transfer Protocol. <https://www.rfc-editor.org/info/rfc5321/>
2. RFC 8314, Cleartext Considered Obsolete: Use of TLS for Email Submission and Access. <https://www.rfc-editor.org/info/rfc8314/>
3. RFC 7208, Sender Policy Framework. <https://www.rfc-editor.org/info/rfc7208/>
4. RFC 6376, DomainKeys Identified Mail Signatures. <https://www.rfc-editor.org/info/rfc6376/>
5. RFC 7489, Domain-based Message Authentication, Reporting, and Conformance. <https://www.rfc-editor.org/info/rfc7489/>
6. Google, Email sender guidelines. <https://support.google.com/a/answer/81126>
7. RFC 8058, Signaling One-Click Functionality for List Email Headers. <https://www.rfc-editor.org/info/rfc8058/>
8. Federal Trade Commission, CAN-SPAM Act: A Compliance Guide for Business. <https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business>
