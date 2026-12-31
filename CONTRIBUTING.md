# Contributing to Awesome Indian Government Portals

Thank you for helping keep this directory accurate and scam-free!

## Rules
1. Only submit **official** `.gov.in`, `.nic.in`, `.ac.in`, or verified statutory/national institutional URLs (`https://` required).
2. No affiliate links, blog redirects, or third-party unofficial sites.
3. Add both English (`name`) and Hindi (`name_hi`) labels.
4. Run validation before opening a Pull Request:
   ```bash
   python3 verify_portals.py
   python3 -m unittest discover -s tests -v
   ```
