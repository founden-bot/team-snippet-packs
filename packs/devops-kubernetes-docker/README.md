# DevOps, Kubernetes, Docker & SSH Snippets for Mac

13 daily infrastructure one-liners for iTerm2, Warp, Ghostty, Terminal.app, and SSH sessions. Type /kpods, /dclean, /ports, or /sslcheck and edit flags before running.

- **Audience:** SREs, platform engineers, backend developers, and Linux sysadmins on Mac
- **1-Click Import into Slashtype:** [Import all 13 shortcuts](https://slashtype.co/app/import?pack=devops-kubernetes-docker)
- **Interactive Web Preview:** [slashtype.co/snippet-packs/devops-kubernetes-docker](https://slashtype.co/snippet-packs/devops-kubernetes-docker)
- **Migrate from TextExpander / Alfred / Raycast / Espanso:** [Browser CSV Importer & Savings Calculator](https://slashtype.co/import-snippets)
- **Plans:** Free for 20 snippets on 1 Mac | [$39 once for life (5 Macs)](https://slashtype.co/pricing) | [$240/yr flat Team (up to 25 Macs)](https://slashtype.co/teams)

## Included Files
- `raycast.json` (Raycast & Slashtype JSON)
- `espanso.yml` (Espanso YAML)
- `textexpander.csv` (TextExpander & aText CSV)

## Shortcuts

| Keyword | Name | Preview |
| --- | --- | --- |
| `/kpods` | Kubernetes pods sorted by restarts | kubectl get pods -n {cursor}default -o wide --sort-by='.status.containerStatuses[0].restartCount' |
| `/klogs` | Tail Kubernetes pod logs with timestamps | kubectl logs -f --tail=200 --timestamps -n [namespace] {cursor} |
| `/kexec` | Interactive shell inside Kubernetes pod | kubectl exec -it -n [namespace] {cursor} -- /bin/sh |
| `/dclean` | Prune stopped Docker containers and dangling images | docker container prune -f && docker image prune -f && docker system df |
| `/dcomp` | Rebuild and tail Docker Compose stack | docker compose up -d --build {cursor} && docker compose logs -f --tail=100 |
| `/sshfwd` | SSH local port-forward tunnel | ssh -N -L {cursor}5432:127.0.0.1:5432 [user]@[bastion-host] |
| `/ports` | Find process listening on macOS port | lsof -nP -iTCP:{cursor}3000 -sTCP:LISTEN |
| `/tfplan` | Terraform plan out to review file | terraform fmt -check && terraform validate && terraform plan -out=tfplan.binary |
| `/awswho` | Verify active AWS CLI identity | aws sts get-caller-identity --output table |
| `/sslcheck` | Inspect live TLS certificate expiry | echo \| openssl s_client -servername {cursor}example.com -connect example.com:443 2>/dev/null \| openssl x509 -noout -su |
| `/curljson` | cURL JSON POST with timing summary | curl -sS -w '\nHTTP %{http_code} in %{time_total}s\n' -X POST '{cursor}' -H 'Content-Type: application/json' -d '{}' |
| `/journal` | Tail systemd service errors over SSH | journalctl -u {cursor}[service] -n 200 -f --no-pager |
| `/ghpr` | Check GitHub PR checks via gh CLI | gh pr checks --watch |
