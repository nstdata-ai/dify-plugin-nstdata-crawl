from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from crawl import CrawlError, cookies_for_url, validate_key


class NstdataProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            if credentials.get("cookie_secret"):
                cookies_for_url(credentials["cookie_secret"])
            validate_key(credentials.get("api_key", ""))
        except CrawlError as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
