class Processor:
    def __init__(self, config, logger):
        self.config = config
        self.logger = logger

    def run(self):
        success = True
        self.logger.info("Processor started.")

        try:
            self._setup()
            self._execute()

        except Exception as e:
            self.logger.error(f"An error occurred: {e}")
            success = False

        finally:
            self._cleanup()

        if success:
            self.logger.info("Processor finished successfully.")
        else:
            self.logger.warning("Processor finished with errors.")

        return success

    def _setup(self):
        self.logger.info("Running setup step.")
        # Placeholder for setup logic

    def _execute(self):
        self.logger.info("Running execute step.")
        # Placeholder for main automation logic

    def _cleanup(self):
        self.logger.info("Running cleanup step.")
        # Placeholder for cleanup logic