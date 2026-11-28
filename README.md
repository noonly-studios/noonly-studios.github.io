# Guideco Leonida website

Plain static site, no build step. Serves:

- `/` – placeholder home page (proper landing page later)
- `/privacy/` – privacy policy (store listings, AdMob, RevenueCat)
- `/support/` – support page with contact email
- `/imprint/` – Impressum (§ 5 DDG)
- `/app-ads.txt` – AdMob authorised sellers (publisher pub-3422635383501376)

## Preview locally

```sh
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploy

Any static host works. Point it at the repo root (no build command, output directory `/`):

- **Cloudflare Pages / Netlify:** connect the repo, leave the build command empty.
- **GitHub Pages (current):** repo `noonly-studios/noonly-studios.github.io`, deploys from branch `main`, folder `/`, served at https://noonly-studios.github.io/. To move to a custom domain later, add a `CNAME` file and update the store URLs.

## app-ads.txt (step 5)

Create `app-ads.txt` at the root with the line AdMob shows for your publisher ID:

```
google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0
```

The domain must match the developer website entered in Play Console and App Store Connect.
