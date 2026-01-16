import random
import datetime
import time
from faker import Faker

fake = Faker()

# SAP Users and Systems
sap_users = [
    "sap_adm", "pi_admin", "ecc_admin", "sap_basis", "sap_abap",
    "sap_transport", "sap_backup", "sap_monitor", "sap_job", "sap_audit",
    "sap_hana_admin", "sap_gw_admin", "sap_solman", "sap_fiori_admin"
]

sap_systems = [
    "sappi01", "sapecc01", "saphana01", "sapgw01", "sapapp01",
    "sapdev01", "sapqas01", "sapprod01"
]

# SAP T-Codes
sap_tcodes = [
    "SM37", "SM50", "SM21", "SM13", "SM12", "SE38", "SE80", "SM59", "ST22",
    "SM36", "SM35", "SCC1", "SCC3", "SCC4", "SU01", "PFCG", "SICF", "SOST",
    "WE02", "WE05", "WE09", "SBWP", "SWU3", "SE16", "SE16N", "SM30", "SM31"
]

# SAP Commands with Arguments and Possible Errors
sap_commands = [
    ("su - sapadm", "", [""]),
    ("sm37", "check background jobs", ["No jobs found", "Permission denied for job overview"]),
    ("sm50", "process overview", ["No processes running", "Insufficient authorization"]),
    ("sm21", "system logs", ["Log file not found", "Access denied"]),
    ("sm13", "update records", ["No update records found", "Lock table full"]),
    ("sm12", "lock entries", ["No lock entries found", "Lock request timed out"]),
    ("se38", "ABAP editor - program ZTEST_PROGRAM", ["Program ZTEST_PROGRAM not found", "Syntax error in program"]),
    ("se80", "repository browser - package $TMP", ["Package $TMP does not exist", "Repository access denied"]),
    ("sm59", "RFC destinations - check SM59_CONNECTION", ["RFC destination SM59_CONNECTION not found", "Connection failed"]),
    ("st22", "dump analysis - last dump", ["No dumps found", "Dump file corrupted"]),
    ("sm36", "define background job - program RSPO0041", ["Program RSPO0041 not found", "Job scheduling failed"]),
    ("sm35", "job overview - check long-running jobs", ["No jobs found", "Job overview access denied"]),
    ("scc1", "client copy - source 100 target 200", ["Source client 100 does not exist", "Insufficient storage for client copy"]),
    ("scc3", "client transport - transport request DEVK123456", ["Transport request DEVK123456 not found", "Transport failed: target system unavailable"]),
    ("scc4", "client comparison - compare clients 100 and 200", ["Client 100 or 200 does not exist", "Comparison failed: timeout"]),
    ("sapcontrol -nr 00", "function StartSystem", ["Instance 00 not found", "Start failed: system already running"]),
    ("sapcontrol -nr 00", "function StopSystem", ["Instance 00 not found", "Stop failed: system not running"]),
    ("brtools -t online -f backup", "backup -u /backups/sap", ["Backup directory /backups/sap not found", "Backup failed: disk full"]),
    ("tp import DEVK123456 SAPECC01", "client 100", ["Transport request DEVK123456 not found", "Import failed: target client locked"]),
    ("R3trans -d", "transport directory /usr/sap/trans", ["Transport directory /usr/sap/trans not found", "R3trans failed: permission denied"]),
    ("sapinst", "SWPM installation - SAP NetWeaver 7.52", ["SWPM not found", "Installation failed: insufficient disk space"]),
    ("sapcar -xvf", "extract SAR file IMDB_SERVER20_052_0-80002081.SAR", ["SAR file not found", "Extraction failed: corrupted file"]),
    ("hdbnsutil -sr_register", "register HANA system", ["HANA system registration failed", "Connection to HANA system failed"]),
    ("hdbsql -u SYSTEM", "SQL command: SELECT * FROM SYS.M_DATABASE", ["SQL execution failed", "Connection to database failed"])
]

# SAP PI Java Stack Errors
sap_pi_java_errors = [
    "com.sap.aii.af.lib.mp.module.ModuleException: Message processing failed",
    "com.sap.engine.interfaces.messaging.api.exception.MessagingException: JMS connection failed",
    "java.lang.OutOfMemoryError: Java heap space",
    "com.sap.aii.af.service.cpa.CPAException: CPA cache refresh failed",
    "javax.naming.CommunicationException: Connection to Integration Directory failed",
    "com.sap.aii.mapping.api.MapException: XSLT mapping failed",
    "com.sap.aii.af.service.util.concurrent.TimeoutException: Adapter call timed out",
    "java.sql.SQLRecoverableException: Connection to database lost",
    "com.sap.aii.af.service.admin.AdminException: Unable to deploy integration content",
    "javax.jms.JMSSecurityException: Unauthorized access to queue"
]

# IP Addresses
ip_addresses = [fake.ipv4() for _ in range(20)]

def generate_sudo_log():
    user = random.choice(sap_users)
    system = random.choice(sap_systems).upper()
    command, args, possible_errors = random.choice(sap_commands)
    ip = random.choice(ip_addresses)
    status = random.choice(["success", "failure"])
    timestamp = datetime.datetime.now()

    if status == "failure":
        error_message = random.choice(possible_errors) if possible_errors else "Unknown error"
        log_entry = (
            f"{timestamp.strftime('%b %d %H:%M:%S')} {system} sudo:     {user} : "
            f"TTY={random.choice(['pts/0', 'pts/1', 'pts/2'])} ; "
            f"PWD=/usr/sap/{system.lower()}/SYS/global ; "
            f"USER=root ; "
            f"COMMAND={command} {args} ; "
            f"ERROR={error_message}"
        )
    else:
        log_entry = (
            f"{timestamp.strftime('%b %d %H:%M:%S')} {system} sudo:     {user} : "
            f"TTY={random.choice(['pts/0', 'pts/1', 'pts/2'])} ; "
            f"PWD=/usr/sap/{system.lower()}/SYS/global ; "
            f"USER=root ; "
            f"COMMAND={command} {args}"
        )
    return log_entry

def generate_failed_sudo_attempt():
    user = random.choice(sap_users)
    system = random.choice(sap_systems).upper()
    command = random.choice(["su - root", "sudo su - oracle", "sudo -u root bash"])
    ip = random.choice(ip_addresses)
    timestamp = datetime.datetime.now()

    log_entry = (
        f"{timestamp.strftime('%b %d %H:%M:%S')} {system} sudo:     {user} : "
        f"user NOT in sudoers ; "
        f"TTY={random.choice(['pts/0', 'pts/1', 'pts/2'])} ; "
        f"PWD=/usr/sap/{system.lower()}/SYS/global ; "
        f"USER=root ; "
        f"COMMAND={command}"
    )
    return log_entry

def generate_tcode_log():
    user = random.choice(sap_users)
    system = random.choice(sap_systems).upper()
    tcode = random.choice(sap_tcodes)
    ip = random.choice(ip_addresses)
    status = random.choice(["success", "failure"])
    timestamp = datetime.datetime.now()

    if status == "failure":
        error_message = random.choice([
            f"T-code {tcode} not authorized for user {user}",
            f"T-code {tcode} does not exist",
            f"System error executing {tcode}"
        ])
        log_entry = (
            f"{timestamp.strftime('%b %d %H:%M:%S')} {system} sap-tcode:     {user} : "
            f"TCODE={tcode} ; "
            f"STATUS=FAILED ; "
            f"ERROR={error_message}"
        )
    else:
        log_entry = (
            f"{timestamp.strftime('%b %d %H:%M:%S')} {system} sap-tcode:     {user} : "
            f"TCODE={tcode} ; "
            f"STATUS=SUCCESS"
        )
    return log_entry

def generate_pi_java_error():
    system = random.choice(["SAPPI01", "SAPPI02"])
    error = random.choice(sap_pi_java_errors)
    timestamp = datetime.datetime.now()

    log_entry = (
        f"{timestamp.strftime('%b %d %H:%M:%S')} {system} sap-pi-java: "
        f"EXCEPTION: {error}"
    )
    return log_entry

def continuously_generate_logs(interval=1, log_file="sap_logs.log"):
    print(f"Generating SAP logs continuously. Writing to {log_file}. Press Ctrl+C to stop.")
    try:
        with open(log_file, "a") as file:
            while True:
                # Randomly select a log type
                log_type = random.choice(["sudo", "failed_sudo", "tcode", "pi_java_error"])

                if log_type == "sudo":
                    log_entry = generate_sudo_log()
                elif log_type == "failed_sudo":
                    log_entry = generate_failed_sudo_attempt()
                elif log_type == "tcode":
                    log_entry = generate_tcode_log()
                elif log_type == "pi_java_error":
                    log_entry = generate_pi_java_error()

                print(log_entry)
                file.write(log_entry + "\n")
                file.flush()
                time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped generating logs.")

if __name__ == "__main__":
    continuously_generate_logs(interval=1)
