# Data#3 Security Hardening Guides: instructions for Claude

Static website: hardening checklists for Cisco, Microsoft and Palo Alto Networks, one product per page.
The release artifact is `guide/site/`: plain HTML, CSS and JS, built and committed on the authoring machine. The server needs no runtime, database or build tools.

## Server details

Fill these in on the first deployment. If a value is blank, ask the user, then record the answer here and commit it.

| Setting | Value |
|---|---|
| Web server (nginx / Apache / IIS) | |
| Web root (dedicated folder; site only) | |
| Public URL | |
| Repo clone on the server | |
| Server user that runs the deploy | |

## Publish (deploy the latest `main` to the server)

Run these steps in order. Stop and report if any check fails; never publish a partial or failed build.

1. **Update the clone.**
   `git -C <clone> fetch origin && git -C <clone> checkout main && git -C <clone> pull --ff-only`.
   If the clone doesn't exist yet, see "First-time setup" below.
2. **Check the artifact is present.** `guide/site/index.html`, `guide/site/assets/search-index.js` and the product pages must exist (`ls guide/site/*.html | wc -l` should be about 140: product, capability, print and reference pages). Don't rebuild on the server unless the user asks: `site/` is built and checked before every commit.
3. **Back up the current site.**
   `tar -czf ~/hardening-guides-backup-$(date +%Y%m%d-%H%M).tgz -C <web root> .`
   Keep the last 5 backups and delete older ones.
4. **Show the user what will change, and get a yes before copying.**
   `rsync -rcn --delete --itemize-changes guide/site/ <web root>/`
5. **Copy.** `rsync -rc --delete guide/site/ <web root>/`
   - The trailing slashes matter. `--delete` is safe only because the web root holds nothing but this site; check that before the first run.
   - This copies the hidden `.htaccess` and the `web.config`. Keep them: Apache and IIS use them for the security headers.
   - Never copy `guide/content/`, `review/`, `guide/deploy/nginx.conf` or anything outside `guide/site/` into the web root.
6. **nginx only, and only if `guide/deploy/nginx.conf` changed since the last deploy** (`git diff <last deployed commit> -- guide/deploy/nginx.conf`):
   - Merge the change into the live server block. Keep the live `server_name`, certificate paths and `root`.
   - Run `sudo nginx -t`. Reload with `sudo systemctl reload nginx` only if the test passes, and only with the user's OK.
7. **Verify the live site.** Each check must pass:
   - `curl -s -o /dev/null -w '%{http_code}\n' <URL>/` returns 200.
   - The same returns 200 for `<URL>/cisco-catalyst-standalone.html`, `<URL>/print-cisco-catalyst-standalone.html` and `<URL>/assets/search-index.js`.
   - `curl -sI <URL>/ | grep -iE 'content-security-policy|strict-transport-security|x-frame-options|x-content-type-options'` shows all four headers. A missing header means the server config isn't applied; report it.
   - `curl -s -o /dev/null -w '%{http_code}\n' <URL>/.htaccess` returns 403 or 404, never 200.
8. **Record the deploy.** Note the deployed commit (`git rev-parse --short HEAD`) and the date in "Deploy log" below, commit with the message `Deploy <commit>`, and push.

**Rollback:** `rsync -rc --delete` from an extracted backup to the web root, or check out the previous good commit and repeat steps 4, 5 and 7.

## First-time setup

- **Repo access.** The repo is private, so use a read-only deploy key:
  1. On the server, run `ssh-keygen -t ed25519 -f ~/.ssh/hardenup_deploy -N ""`.
  2. The user adds the `.pub` key under GitHub repo Settings › Deploy keys, read-only.
  3. Clone with `GIT_SSH_COMMAND='ssh -i ~/.ssh/hardenup_deploy' git clone git@github.com:ggroogle/hardenup.git <clone>`, then set `git -C <clone> config core.sshCommand 'ssh -i ~/.ssh/hardenup_deploy'`.

  Never put a personal access token on the server.
- **Web server.** Use the config for the server in use; full instructions are in `guide/README.md` under "Server security settings".
  - **nginx:** copy `guide/deploy/nginx.conf` to `/etc/nginx/conf.d/`. Set `server_name`, the certificate paths and `root` (the web root). Then `nginx -t` and reload.
  - **Apache:** the vhost needs `AllowOverride All` (for `.htaccess`) and `mod_headers`, and ideally `ServerTokens Prod`.
  - **IIS 10:** add an HTTPS binding, then turn on HSTS and HTTP→HTTPS redirect in IIS Manager.
- Use a valid TLS certificate. The configs send HSTS and redirect to HTTPS.
- Fill in "Server details" above.

## Updating content (authoring machine, not the server)

1. Edit the Markdown: `guide/content/products/<vendor>-<product>.md` (one product per file, grouped Discover / Prioritise / Patch / Harden / Validate), `guide/content/topics/<pillar>-<id>.md` (capability pages) or the reference pages in `guide/content/`. Follow `guide/STYLE.md`.
2. Run `cd guide && python3 build.py`. It must print `Built … pages` with no "broken link", "missing anchor", "unsafe HTML" or CSP-mismatch warnings. The only acceptable warning is the pandoc version notice.
3. Commit the content and the rebuilt `guide/site/` together, then push. Then publish as above.

## Rules

- Get the user's OK before anything that changes the live site or the server config: the copy in step 5, an nginx reload, firewall or certificate changes.
- Don't edit `guide/site/` by hand. It's generated, and the next build overwrites it.
- Don't commit or copy secrets, keys or server credentials into the repo or the web root.
- The guide is public, customer-facing security advice. Don't change its content while deploying; content changes follow "Updating content".

## Deploy log

| Date | Commit | By | Notes |
|---|---|---|---|
