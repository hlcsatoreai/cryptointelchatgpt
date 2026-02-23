import asyncio
from apscheduler.schedulers.background import BackgroundScheduler
from .runner import run_scan

def start_scheduler():
    sched = BackgroundScheduler()
    sched.add_job(lambda: asyncio.run(run_scan()), "interval", minutes=5, id="scan_job", replace_existing=True)
    sched.start()
    return sched
