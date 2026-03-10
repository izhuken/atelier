class ProcessingError(Exception):
    def __init__(self, message: str = "Ошибка проведения операции!"):
        self.message = message
        super().__init__(self.message)
