from config.config_loader import load_config
from logger.logger_setup import setup_logger
from processor.processor import Processor
import sys  # for exiting if needed

def main():
    # 1 Load configuration
    config = load_config()

    # 2 Setup logger
    logger = setup_logger(config.get("log_level", "INFO"))

    logger.info("Controller started.")

    # 3 Instantiate processor
    processor = Processor(config, logger)

    # 4 Run processor
    success = processor.run()

    # 5 Handle result
    if not success:
        logger.error("Processor failed. Controller exiting.")
        sys.exit(1)

    logger.info("Controller finished successfully.")


if __name__ == "__main__":
    main()