# Direct Connect Command Reference

The `direct-connect` command establishes a secure tunnel between your internal network and Rainforest's test execution platform.

```
rainforest direct-connect [options]
```

## Purpose

Direct Connect enables Rainforest to access applications hosted on internal or private networks without exposing them to the public internet. The tunnel allows Rainforest test runners to reach staging servers, development environments, and other non-public systems.

## When to Use

- Testing applications on staging or QA environments behind firewalls
- Running tests against development servers on private networks
- Accessing internal services that cannot be exposed publicly
- Testing pre-production deployments before public release

## Beta Status

Direct Connect is currently in limited availability. Contact your Customer Success Manager or support@rainforestqa.com to request access.

## Setup Process

1. **Install the Rainforest CLI** with Direct Connect support (v3.6.0+)
2. **Create a Direct Connect instance** in the Rainforest app settings to generate a tunnel ID
3. **Launch the tunnel** using the CLI with your tunnel ID
4. **Configure tests** or run groups to use the specific Direct Connect instance

## Options

| Option | Description |
|--------|-------------|
| `--tunnel-id` | The tunnel ID from your Direct Connect instance configuration |

## Limitations

**DNS Resolution**: DNS queries are not resolved through the tunnel. You must use IP addresses or publicly resolvable DNS names to reach internal applications.

**Localhost Access**: The tunnel cannot directly access `localhost` or `127.0.0.1`. Use the machine's internal network IP address (e.g., `192.168.x.x`, `10.x.x.x`) instead.

**IPv6**: Not supported. Use IPv4 addresses only.

## Network Requirements

When a Direct Connect tunnel is active and tests are configured to use it:

- All HTTP and HTTPS traffic from Rainforest test runners routes through the tunnel
- All other network traffic generated during test execution routes through the tunnel
- The tunnel client must have network access to the target internal systems

The tunnel uses WireGuard for the underlying secure connection, with automatic keepalive to maintain connectivity.

## Multiple Instances

You can run multiple Direct Connect tunnels simultaneously to expose different network segments to Rainforest:

- Create separate Direct Connect instances in the app for each environment (QA, staging, etc.)
- Run a tunnel client for each instance with its respective `--tunnel-id`
- Configure different tests or run groups to use different tunnel instances

## Security

- Tunnels use WireGuard encryption with ephemeral key pairs generated at connection time
- Each tunnel session exchanges public keys with the Rainforest server
- Traffic between your network and Rainforest is encrypted end-to-end
- Only Rainforest test execution traffic flows through the tunnel
- The tunnel client runs in userspace without requiring root privileges or system network changes

## API Endpoint

The CLI calls `POST /direct_connect` to establish the tunnel connection, providing the client's public key and receiving server connection details.
