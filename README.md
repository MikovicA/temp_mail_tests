# Temp Mail Selenium Tests

## Šta testovi rade
- `test_accounts.py`  
  Kreira novi nalog preko Mail.tm API. Testira validne i nevalidne domene.
- `test_domains.py`  
  Dohvata listu dostupnih domena.
- `test_messages.py`  
  Dohvata poruke iz inboxa i testira API za poruke.
- `test_token.py`  
  Kreira token za autentifikaciju.
- `test_e2e_selenium.py`  
  End-to-End test koji otvara frontend Mail.tm, proverava automatsko logovanje i brisanje prve poruke u inboxu.

## Skip-ovani testovi
- `Inbox je prazan` → legit skip, nema poruka za testiranje brisanja.
- `Rate limit (429)` → API blokirao zahtev, nije greška skripte.

## Kako pokrenuti
1. Aktiviraj virtualno okruženje:
   ```bash
   venv\Scripts\activate
