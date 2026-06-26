import os
from scripts.logger import log_message

try:
    os.system("python3 scripts/extract.py")
    log_message("Extraction completed")

    os.system("python3 scripts/transform.py")
    log_message("Transformation completed")

    os.system("python3 scripts/load.py")
    log_message("Loading completed")

    print("Mini Lakehouse Pipeline Completed!")

    log_message("Pipeline completed successfully")

except Exception as e:
    print("Pipeline failed!")

    log_message(f"Pipeline failed: {str(e)}")