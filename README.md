# PKI & Certificate Lifecycle Management Lab

## Project Overview
A hands-on cybersecurity lab demonstrating Public Key Infrastructure (PKI), code signing, certificate lifecycle management and automated certificate monitoring using OpenSSL and Python in Kali Linux.

## Tools and Technologies
- Kali Linux
- OpenSSL
- Python
- RSA (2048-bit and 4096-bit)
- SHA-256
- X.509 Certificates
- Certificate Revocation Lists (CRLs)

## Project Objectives
- Configure Root and Intermediate Certificate Authorities.
- Generate RSA key pairs and Certificate Signing Requests (CSRs).
- Issue and validate digital certificates.
- Demonstrate digital signing and file integrity verification.
- Detect file tampering.
- Simulate certificate renewal and revocation.
- Automate certificate monitoring using Python.

## PKI Architecture

Root Certificate Authority
    |
    v
Intermediate Certificate Authority
    |
    v
Code Signing Certificate

## Practical Implementation

### 1. Certificate Authority Configuration
Configured Root and Intermediate CAs with passphrase-protected RSA private keys.

### 2. Certificate Issuance
Generated CSRs and issued X.509 certificates with code-signing extensions.

### 3. Digital Signing and Integrity Verification
Signed a sample release file using RSA and SHA-256. Verified the signature and demonstrated verification failure after file modification.

### 4. Certificate Chain Validation
Successfully validated the signing certificate against the Intermediate and Root CAs.

### 5. Certificate Renewal and Revocation
Simulated certificate renewal through reissuance, generated CRLs and verified revoked certificate status.

### 6. Automated Certificate Monitoring
Developed Python scripts to monitor certificate expiration, validate certificate chains, detect revoked certificates and generate configurable renewal warnings.

## Results

| Test | Result |
|---|---|
| Certificate issuance | Successful |
| Digital signature verification | Successful |
| File tampering detection | Successful |
| Certificate chain validation | Successful |
| Certificate renewal simulation | Successful |
| Certificate revocation detection | Successful |
| Automated certificate monitoring | Successful |

## Sample Monitoring Output

| Certificate | Days Remaining | Status |
|---|---:|---|
| ca.crt | 364 | LAB TRUST ANCHOR |
| int.crt | 179 | VALID |
| signer.crt | 89 | REVOKED |
| signer2-renewed.crt | 89 | RENEW SOON |
| signer2.crt | 89 | RENEW SOON |

The renewal warning test used a configurable threshold of 100 days.

## Skills Demonstrated
- Public Key Infrastructure (PKI)
- Certificate lifecycle management
- Cryptography and digital signatures
- Secure private key handling
- Certificate chain validation
- Python-based security automation
- Certificate expiration and revocation monitoring

## Security Considerations
Private keys are protected with passphrases. Sensitive key material and generated CA files are excluded from this repository.

## Disclaimer
This project was conducted in a controlled personal lab for educational purposes. It is not a production PKI or code-signing system.

## Author
Gouri Nandana B
B.Tech Computer Science and Engineering
