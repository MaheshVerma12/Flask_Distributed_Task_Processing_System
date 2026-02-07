import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=dotenv_path)

import time
import random
import redis
from app import create_app
from app.job_service import update_status, handle_failure

STREAM="jobs-stream"
GROUP="job-workers"
CONSUMER="worker-1"

r=redis.Redis(host="localhost",port=6379, decode_responses=True)

try:
    r.xgroup_create(STREAM, GROUP, id="$", mkstream=True) 

except:
    pass 

print("Worker running with failure handling.")

app = create_app()

while True:
    events=r.xreadgroup(
    GROUP,
    CONSUMER,
    {STREAM:">"},
    count=1,
    block=5000 
    )

    if not events:
        continue 

    for _,messages in events:
        for msg_id, data in messages:
            job_id=data["job_id"]

            try:
                with app.app_context():
                    update_status(job_id, "started")
                    time.sleep(2)
                    
                    update_status(job_id, "processing")
                    time.sleep(2)

                    #Simulated random failure. 
                    if random.random()<0.4:
                        raise Exception("Random processing error!") 
                    
                    time.sleep(2)
                    update_status(job_id, "completed")
                    r.xack(STREAM, GROUP, msg_id) 

            except Exception as e:
                with app.app_context():
                    handle_failure(job_id, e)

                r.xack(STREAM, GROUP, msg_id) 

    
