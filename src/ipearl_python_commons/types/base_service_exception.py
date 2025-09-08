class BaseServiceError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(code)
        self.error_code = code
        self.error_message = message

    def __str__(self):
        return f"{self.error_code}: {self.error_message}"
