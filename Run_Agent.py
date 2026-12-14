import subprocess
import signal
import time
import sys


class AccessGuideProcessManager:

    def __init__(self):
        self.processes = []

    def start_api(self):
        """
        Start FastAPI application.
        """

        print("\n[INFO] Starting FastAPI server...")

        proc = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "uvicorn",
                "app.main:app",
                "--host",
                "0.0.0.0",
                "--port",
                "8000",
                "--reload"
            ]
        )

        self.processes.append(
            ("FastAPI", proc)
        )

    def start_executor(self):

        print("[INFO] Starting Executor...")

        proc = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "app.executor"
            ]
        )

        self.processes.append(
            ("Executor", proc)
        )

    def start_document_ingestion(self):

        print("[INFO] Starting Document Worker...")

        proc = subprocess.Popen(
            [
                sys.executable,
                "app/services/search_service.py"
            ]
        )

        self.processes.append(
            ("Search Service", proc)
        )

    def monitor(self):

        print(
            "\n[INFO] Monitoring processes...\n"
        )

        while True:

            for name, proc in self.processes:

                status = proc.poll()

                if status is None:

                    print(
                        f"{name:<20} RUNNING"
                    )

                else:

                    print(
                        f"{name:<20} EXITED ({status})"
                    )

            print("-" * 40)

            time.sleep(10)

    def shutdown(self):

        print(
            "\n[INFO] Shutting down..."
        )

        for name, proc in self.processes:

            print(
                f"Stopping {name}"
            )

            proc.terminate()

        for _, proc in self.processes:

            proc.wait()

        print(
            "[INFO] Shutdown complete"
        )


def signal_handler(
    sig,
    frame
):

    global manager

    manager.shutdown()

    sys.exit(0)


manager = AccessGuideProcessManager()

signal.signal(
    signal.SIGINT,
    signal_handler
)

signal.signal(
    signal.SIGTERM,
    signal_handler
)


if __name__ == "__main__":

    manager.start_api()

    manager.start_executor()

    try:

        manager.monitor()

    except KeyboardInterrupt:

        manager.shutdown()