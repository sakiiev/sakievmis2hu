class BooruError(Exception):
    """Booru errors"""


class BooruNotSupported(BooruError):
    def __init__(self, *args: str) -> None:
        self.args = args
        super().__init__(f"Booru not supported: {', '.join(args)}")


class BooruInvalidLink(BooruError):
    def __init__(self, error: str) -> None:
        self.error = error
        super().__init__(f"Invalid booru link: {error}")


class BooruRequestError(BooruError):
    def __init__(self, error: str) -> None:
        self.error = error
        super().__init__(f"Error while requesting booru site: {error}")


class ConfigError(Exception):
    """Basic error for config"""


class MissingCredentialsError(ConfigError):
    def __init__(self, *args: str) -> None:
        self.args = args
        super().__init__(f"Missing credentials: {', '.join(args)}")
