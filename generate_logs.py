"""
generate_logs.py
Generates 30-50 realistic mock log files in a 'logs/' directory.
A random percentage will contain "successful" entries,
while the rest contain either "error" or "exception" entries.
"""

import os
import random
import string
from datetime import datetime, timedelta

LOG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")

# Realistic service/module names
SERVICES = [
    "auth-service", "api-gateway", "user-manager", "payment-processor",
    "notification-engine", "data-pipeline", "cache-layer", "scheduler",
    "file-handler", "session-manager", "db-connector", "load-balancer",
    "email-service", "webhook-dispatcher", "config-loader", "health-monitor",
]

# Log levels
LEVELS = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

# Realistic contextual messages
SUCCESS_MESSAGES = [
    "Request processed successful in {ms}ms",
    "User authentication successful for user_id={uid}",
    "Database query executed successful — {rows} rows returned",
    "File upload successful: {filename} ({size}KB)",
    "Health check successful — all services responding",
    "Cache refresh successful — {entries} entries updated",
    "Payment transaction successful — txn_id={txn}",
    "Email delivery successful to {email}",
    "Session token renewal successful for session={sid}",
    "Configuration reload successful — {count} keys loaded",
    "Backup completed successful — snapshot_id={snap}",
    "Webhook delivery successful to endpoint {url}",
    "Batch job completed successful — processed {n} records",
    "Connection pool successful expanded to {pool} connections",
    "SSL certificate verification successful for {domain}",
]

ERROR_MESSAGES = [
    "error: Connection refused to database host 10.0.3.{ip}:{port}",
    "error: Timeout exceeded (30000ms) while waiting for response from upstream",
    "error: Failed to parse JSON payload — unexpected token at position {pos}",
    "error: Disk space critically low on /dev/sda1 ({pct}% used)",
    "error: Authentication failed for user_id={uid} — invalid credentials",
    "error: Rate limit exceeded for client IP {ip_addr} — 429 Too Many Requests",
    "error: Unable to write to file /var/log/app/{filename} — Permission denied",
    "error: DNS resolution failed for host {host}",
    "error: SSL handshake error with upstream server — certificate expired",
    "error: Memory allocation failed — OOM killer invoked for PID {pid}",
    "error: Deadlock detected on table 'transactions' — rolling back",
    "error: Max retry attempts (5) reached for queue message id={msg_id}",
]

EXCEPTION_MESSAGES = [
    "exception: NullPointerException at com.app.service.UserManager.getProfile(UserManager.java:{line})",
    "exception: IndexOutOfBoundsException — tried to access index {idx} of array with length {length}",
    "exception: FileNotFoundException — /opt/app/config/{filename} does not exist",
    "exception: ConnectionPoolExhaustedException — all {pool} connections in use",
    "exception: IllegalStateException — cannot modify resource after finalization",
    "exception: SocketTimeoutException after {ms}ms waiting on port {port}",
    "exception: SerializationException — unable to deserialize message from topic '{topic}'",
    "exception: StackOverflowError in recursive call at depth {depth}",
    "exception: ClassCastException — cannot cast {type_a} to {type_b}",
    "exception: ConcurrentModificationException on HashMap during iteration",
    "exception: OutOfMemoryError — Java heap space exceeded ({mem}MB allocated)",
    "exception: ArithmeticException — division by zero in module billing.calculator",
]

INFO_MESSAGES = [
    "Incoming request: {method} {path} from {ip_addr}",
    "Starting scheduled job: {job_name}",
    "Worker thread pool initialized with {n} threads",
    "Listening on 0.0.0.0:{port}",
    "Loading configuration from /etc/app/config.yml",
    "Garbage collection completed in {ms}ms — freed {mem}MB",
    "New client connection from {ip_addr}:{port}",
    "Processing batch {batch_id} — {n} items queued",
    "Rotating log file — archiving {filename}",
    "Heartbeat received from node {node_id}",
]


def random_id(length=8):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))


def random_ip():
    return f"{random.randint(10, 192)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"


def fill_template(template):
    """Replace placeholders with realistic random values."""
    replacements = {
        "{ms}": str(random.randint(1, 9999)),
        "{uid}": random_id(6),
        "{rows}": str(random.randint(1, 50000)),
        "{filename}": random.choice(["data.csv", "report.pdf", "upload.png", "backup.tar.gz", "config.yml"]),
        "{size}": str(random.randint(1, 10240)),
        "{entries}": str(random.randint(10, 5000)),
        "{txn}": f"TXN-{random_id(10).upper()}",
        "{email}": f"user{random.randint(1, 999)}@example.com",
        "{sid}": random_id(12),
        "{count}": str(random.randint(5, 200)),
        "{snap}": f"snap-{random_id(8)}",
        "{url}": f"https://hooks.example.com/{random_id(6)}",
        "{n}": str(random.randint(10, 10000)),
        "{pool}": str(random.choice([25, 50, 100, 200])),
        "{domain}": random.choice(["api.example.com", "cdn.example.com", "db.internal.local"]),
        "{ip}": str(random.randint(1, 254)),
        "{port}": str(random.choice([3306, 5432, 6379, 8080, 8443, 9200, 27017])),
        "{pos}": str(random.randint(1, 500)),
        "{pct}": str(random.randint(90, 99)),
        "{ip_addr}": random_ip(),
        "{host}": random.choice(["db-primary.internal", "cache-01.internal", "queue.internal"]),
        "{pid}": str(random.randint(1000, 65535)),
        "{msg_id}": random_id(10),
        "{line}": str(random.randint(10, 999)),
        "{idx}": str(random.randint(5, 100)),
        "{length}": str(random.randint(1, 5)),
        "{topic}": random.choice(["orders", "events", "notifications", "user-updates"]),
        "{depth}": str(random.randint(500, 5000)),
        "{type_a}": random.choice(["String", "Integer", "HashMap"]),
        "{type_b}": random.choice(["List", "UserDTO", "ResponseEntity"]),
        "{mem}": str(random.randint(256, 4096)),
        "{method}": random.choice(["GET", "POST", "PUT", "DELETE", "PATCH"]),
        "{path}": random.choice(["/api/v1/users", "/api/v1/orders", "/health", "/api/v1/payments", "/auth/token"]),
        "{job_name}": random.choice(["cleanup_expired_sessions", "generate_reports", "sync_inventory", "purge_cache"]),
        "{batch_id}": f"BATCH-{random_id(6).upper()}",
        "{node_id}": f"node-{random.randint(1, 12):02d}",
    }
    result = template
    for key, value in replacements.items():
        result = result.replace(key, value)
    return result


def generate_timestamp(base_time, offset_seconds):
    """Generate a realistic log timestamp."""
    ts = base_time + timedelta(seconds=offset_seconds)
    return ts.strftime("%Y-%m-%d %H:%M:%S,%f")[:-3]


def generate_log_content(outcome):
    """
    Generate realistic multi-line log content.
    outcome: 'success', 'error', or 'exception'
    """
    lines = []
    base_time = datetime.now() - timedelta(hours=random.randint(1, 72))
    service = random.choice(SERVICES)
    elapsed = 0

    num_lines = random.randint(30, 120)

    for _ in range(num_lines):
        elapsed += random.uniform(0.01, 5.0)
        timestamp = generate_timestamp(base_time, elapsed)
        pid = random.randint(1000, 65535)
        tid = f"0x{random.randint(0x1000, 0xFFFF):04x}"

        # Mix in normal INFO/DEBUG lines throughout
        if random.random() < 0.6:
            level = random.choice(["DEBUG", "INFO", "INFO", "INFO"])
            msg = fill_template(random.choice(INFO_MESSAGES))
            lines.append(f"[{timestamp}] [{level}] [{service}] [PID:{pid}] [TID:{tid}] {msg}")
        else:
            # Inject outcome-specific messages
            if outcome == "success":
                level = random.choice(["INFO", "INFO", "DEBUG"])
                msg = fill_template(random.choice(SUCCESS_MESSAGES))
                lines.append(f"[{timestamp}] [{level}] [{service}] [PID:{pid}] [TID:{tid}] {msg}")
            elif outcome == "error":
                level = random.choice(["ERROR", "WARNING", "CRITICAL"])
                msg = fill_template(random.choice(ERROR_MESSAGES))
                lines.append(f"[{timestamp}] [{level}] [{service}] [PID:{pid}] [TID:{tid}] {msg}")
            else:  # exception
                level = "CRITICAL"
                msg = fill_template(random.choice(EXCEPTION_MESSAGES))
                lines.append(f"[{timestamp}] [{level}] [{service}] [PID:{pid}] [TID:{tid}] {msg}")
                # Add a mini stack trace sometimes
                if random.random() < 0.4:
                    lines.append(f"    at com.app.internal.{random.choice(['Handler', 'Processor', 'Service'])}.execute(Unknown Source)")
                    lines.append(f"    at com.app.core.Dispatcher.dispatch(Dispatcher.java:{random.randint(50, 300)})")
                    lines.append(f"    at java.base/java.lang.Thread.run(Thread.java:{random.randint(800, 900)})")

    return "\n".join(lines) + "\n"


def main():
    os.makedirs(LOG_DIR, exist_ok=True)

    num_files = random.randint(30, 50)
    success_pct = random.randint(20, 80)
    num_success = round(num_files * success_pct / 100)
    num_fail = num_files - num_success

    outcomes = (["success"] * num_success +
                ["error"] * (num_fail // 2) +
                ["exception"] * (num_fail - num_fail // 2))
    random.shuffle(outcomes)

    print(f"Generating {num_files} log files in '{LOG_DIR}/'")
    print(f"  → {num_success} successful ({success_pct}%)")
    print(f"  → {num_fail // 2} error")
    print(f"  → {num_fail - num_fail // 2} exception")
    print()

    for i, outcome in enumerate(outcomes, start=1):
        service = random.choice(SERVICES)
        date_str = (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y%m%d")
        filename = f"{service}_{date_str}_{random_id(4)}.txt"
        filepath = os.path.join(LOG_DIR, filename)

        content = generate_log_content(outcome)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        status_label = "✓ successful" if outcome == "success" else f"✗ {outcome}"
        print(f"  [{i:02d}/{num_files}] {filename}  — {status_label}")

    print(f"\nDone! {num_files} log files written to '{LOG_DIR}/'")


if __name__ == "__main__":
    main()
