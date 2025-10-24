import os 

def logger_conf():
    """
    Basic logger settings
    """
    import logging
    # Define a custom log format with date and time formatting
    log_format = "%(asctime)s - %(levelname)s - %(module)s - %(lineno)d - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    log_file_path = os.getenv('LOG_PATH',default='agent.log')
    # Configure logging with the custom format and date/time format
    logging.basicConfig(format=log_format, datefmt=date_format, level=logging.DEBUG,filename=log_file_path)
    return logging
  
    