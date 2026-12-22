# M05 Container Security Runbook

## 1. Inspect a container

    docker inspect CONTAINER_NAME

Review:
- Config.User
- HostConfig.ReadonlyRootfs
- HostConfig.Privileged
- HostConfig.CapDrop
- HostConfig.SecurityOpt
- HostConfig.Memory
- HostConfig.PidsLimit

## 2. Run a hardened container

Example:

    docker run -d \
      --name APP_NAME \
      --restart=no \
      --user 1000:1000 \
      --read-only \
      --cap-drop ALL \
      --security-opt no-new-privileges:true \
      --pids-limit 100 \
      --memory 128m \
      --cpus 0.5 \
      -p 127.0.0.1:18081:8080 \
      IMAGE_NAME

Use a unique container name and an available local port.

## 3. Verify application behavior

    curl -i http://127.0.0.1:18081/
    curl -i http://127.0.0.1:18081/health

Expected: HTTP 200.

## 4. Verify runtime health

    docker inspect APP_NAME \
      --format 'Status={{.State.Status}} Health={{.State.Health.Status}}'

## 5. Scan an image

    trivy image --scanners vuln IMAGE_NAME

For OS package findings only:

    trivy image --scanners vuln --pkg-types os IMAGE_NAME

Document scanner scope and limitations. A zero OS finding count
does not prove that the complete image is vulnerability-free.

## 6. Operational safety

- Do not modify the M10 Mosquitto container as part of M05.
- Do not modify Minikube as part of M05.
- Do not expose test services on public interfaces.
- Review image findings before applying upgrades.
- Rebuild and rescan after remediation.
