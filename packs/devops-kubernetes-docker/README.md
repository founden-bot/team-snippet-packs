# DevOps, Kubernetes, Docker & SSH Snippets for Mac

13 daily infrastructure one-liners for iTerm2, Warp, Ghostty, Terminal.app, and SSH sessions. Type /kpods, /dclean, /ports, or /sslcheck and edit flags before running.

- **Audience:** SREs, platform engineers, backend developers, and Linux sysadmins on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=devops-kubernetes-docker) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/devops-kubernetes-docker)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/kpods` - Kubernetes pods sorted by restarts
```text
kubectl get pods -n {cursor}default -o wide --sort-by='.status.containerStatuses[0].restartCount'
```

### `/klogs` - Tail Kubernetes pod logs with timestamps
```text
kubectl logs -f --tail=200 --timestamps -n [namespace] {cursor}
```

### `/kexec` - Interactive shell inside Kubernetes pod
```text
kubectl exec -it -n [namespace] {cursor} -- /bin/sh
```

### `/dclean` - Prune stopped Docker containers and dangling images
```text
docker container prune -f && docker image prune -f && docker system df
```

### `/dcomp` - Rebuild and tail Docker Compose stack
```text
docker compose up -d --build {cursor} && docker compose logs -f --tail=100
```

### `/sshfwd` - SSH local port-forward tunnel
```text
ssh -N -L {cursor}5432:127.0.0.1:5432 [user]@[bastion-host]
```

### `/ports` - Find process listening on macOS port
```text
lsof -nP -iTCP:{cursor}3000 -sTCP:LISTEN
```

### `/tfplan` - Terraform plan out to review file
```text
terraform fmt -check && terraform validate && terraform plan -out=tfplan.binary
```

### `/awswho` - Verify active AWS CLI identity
```text
aws sts get-caller-identity --output table
```

### `/sslcheck` - Inspect live TLS certificate expiry
```text
echo | openssl s_client -servername {cursor}example.com -connect example.com:443 2>/dev/null | openssl x509 -noout -subject -issuer -dates
```

### `/curljson` - cURL JSON POST with timing summary
```text
curl -sS -w '\nHTTP %{http_code} in %{time_total}s\n' -X POST '{cursor}' -H 'Content-Type: application/json' -d '{}'
```

### `/journal` - Tail systemd service errors over SSH
```text
journalctl -u {cursor}[service] -n 200 -f --no-pager
```

### `/ghpr` - Check GitHub PR checks via gh CLI
```text
gh pr checks --watch
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
