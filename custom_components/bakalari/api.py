"""Async API client for Bakalari API v3."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
import logging
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit

import aiohttp

from .const import (
    CLIENT_ID,
    DEFAULT_TIMEOUT,
    EVENTS_LOOKBACK_DAYS,
    EVENTS_MY_ENDPOINT,
    HOMEWORKS_ACTUAL_COUNT_ENDPOINT,
    HOMEWORKS_ENDPOINT,
    HOMEWORKS_STUDENT_DONE_ENDPOINT,
    HOMEWORKS_LOOKAHEAD_DAYS,
    HOMEWORKS_LOOKBACK_DAYS,
    KOMENS_NOTICEBOARD_ENDPOINT,
    KOMENS_NOTICEBOARD_UNREAD_ENDPOINT,
    KOMENS_RECEIVED_ENDPOINT,
    KOMENS_RECEIVED_UNREAD_ENDPOINT,
    KOMENS_SENT_ENDPOINT,
    LOGIN_ENDPOINT,
    MARKS_ENDPOINT,
    SUBJECTS_ENDPOINT,
    TIMETABLE_ACTUAL_ENDPOINT,
    USER_AGENT,
    USER_ENDPOINT,
)

_LOGGER = logging.getLogger(__name__)


class BakalariApiError(Exception):
    """Base exception for the Bakalari API client."""


class BakalariAuthenticationError(BakalariApiError):
    """Raised when authentication fails."""


class BakalariConnectionError(BakalariApiError):
    """Raised when the remote Bakalari instance cannot be reached."""


@dataclass(slots=True)
class BakalariValidationResult:
    """Validation result returned during config flow."""

    base_url: str
    title: str
    user_uid: str
    user: dict[str, Any]


def normalize_base_url(raw_url: str) -> str:
    """Normalize a user-provided Bakalari URL to its base address."""
    raw_url = raw_url.strip()
    if not raw_url:
        raise ValueError("URL cannot be empty")

    if "://" not in raw_url:
        raw_url = f"https://{raw_url}"

    parsed = urlsplit(raw_url)
    if not parsed.scheme or not parsed.netloc:
        raise ValueError("Invalid URL")

    path_segments = [segment for segment in parsed.path.split("/") if segment]
    while path_segments and path_segments[-1].lower().startswith("login"):
        path_segments.pop()

    if len(path_segments) >= 2 and path_segments[-2].lower() == "api" and path_segments[-1] == "3":
        path_segments = path_segments[:-2]

    if len(path_segments) >= 1 and path_segments[-1].lower() == "api":
        path_segments = path_segments[:-1]

    normalized_path = f"/{'/'.join(path_segments)}" if path_segments else ""
    return urlunsplit((parsed.scheme, parsed.netloc, normalized_path, "", "")).rstrip("/")


def build_unique_id(base_url: str, user_uid: str) -> str:
    """Build a stable unique ID for one Bakalari child/account."""
    return f"{base_url.lower()}::{user_uid}"


class BakalariApiClient:
    """Minimal async client for Bakalari API v3."""

    def __init__(
        self,
        session: aiohttp.ClientSession,
        base_url: str,
        username: str,
        password: str,
    ) -> None:
        """Initialize the API client."""
        self._session = session
        self._base_url = normalize_base_url(base_url)
        self._username = username
        self._password = password
        self._access_token: str | None = None
        self._refresh_token: str | None = None
        self._access_token_expires_at: datetime | None = None

    @property
    def base_url(self) -> str:
        """Return the normalized Bakalari base URL."""
        return self._base_url

    async def async_validate(self) -> BakalariValidationResult:
        """Validate credentials and fetch basic user info."""
        await self.async_login()
        user = await self.async_get_user()

        school_name = user.get("SchoolOrganizationName") or "Bakalari"
        full_name = user.get("FullName") or self._username
        user_uid = user.get("UserUID")
        if not user_uid:
            raise BakalariApiError("Missing UserUID in /api/3/user response")

        return BakalariValidationResult(
            base_url=self._base_url,
            title=f"{school_name} - {full_name}",
            user_uid=user_uid,
            user=user,
        )

    async def async_login(self) -> None:
        """Log in using a username and password."""
        payload = {
            "client_id": CLIENT_ID,
            "grant_type": "password",
            "username": self._username,
            "password": self._password,
        }
        token_payload = await self._async_request_token(payload)
        self._store_tokens(token_payload)

    async def async_refresh_access_token(self) -> None:
        """Refresh the access token using the refresh token."""
        if not self._refresh_token:
            raise BakalariAuthenticationError("No refresh token available")

        payload = {
            "client_id": CLIENT_ID,
            "grant_type": "refresh_token",
            "refresh_token": self._refresh_token,
        }
        token_payload = await self._async_request_token(payload)
        self._store_tokens(token_payload)

    async def async_get_user(self) -> dict[str, Any]:
        """Fetch the current user profile."""
        return await self._async_request_json("GET", USER_ENDPOINT)

    async def async_get_marks(self) -> dict[str, Any]:
        """Fetch marks grouped by subject."""
        return await self._async_request_json("GET", MARKS_ENDPOINT)

    async def async_get_subjects(self) -> dict[str, Any]:
        """Fetch subject metadata."""
        return await self._async_request_json("GET", SUBJECTS_ENDPOINT)

    async def async_get_received_messages(self) -> dict[str, Any]:
        """Fetch received Komens messages."""
        return await self._async_request_json("POST", KOMENS_RECEIVED_ENDPOINT, data={})

    async def async_get_sent_messages(self) -> dict[str, Any]:
        """Fetch sent Komens messages."""
        return await self._async_request_json("POST", KOMENS_SENT_ENDPOINT, data={})

    async def async_get_noticeboard_messages(self) -> dict[str, Any]:
        """Fetch noticeboard Komens messages."""
        return await self._async_request_json("POST", KOMENS_NOTICEBOARD_ENDPOINT, data={})

    async def async_get_received_unread_count(self) -> int:
        """Fetch the unread received Komens count."""
        payload = await self._async_request_json("GET", KOMENS_RECEIVED_UNREAD_ENDPOINT)
        return int(payload or 0)

    async def async_get_noticeboard_unread_count(self) -> int:
        """Fetch the unread noticeboard Komens count."""
        payload = await self._async_request_json("GET", KOMENS_NOTICEBOARD_UNREAD_ENDPOINT)
        return int(payload or 0)

    async def async_get_homeworks(self) -> dict[str, Any]:
        """Fetch homeworks in a broad practical date range."""
        today = datetime.now(timezone.utc).date()
        return await self._async_request_json(
            "GET",
            HOMEWORKS_ENDPOINT,
            params={
                "from": (today - timedelta(days=HOMEWORKS_LOOKBACK_DAYS)).isoformat(),
                "to": (today + timedelta(days=HOMEWORKS_LOOKAHEAD_DAYS)).isoformat(),
            },
        )

    async def async_get_actual_homeworks_count(self) -> int:
        """Fetch the count of currently active homeworks."""
        payload = await self._async_request_json("GET", HOMEWORKS_ACTUAL_COUNT_ENDPOINT)
        return int(payload or 0)

    async def async_set_homework_done(self, homework_id: str, done: bool) -> None:
        """Mark one homework as done or not done."""
        encoded_homework_id = quote(homework_id, safe="")
        await self._async_request_json(
            "PUT",
            HOMEWORKS_STUDENT_DONE_ENDPOINT.format(
                homework_id=encoded_homework_id,
                done="true" if done else "false",
            ),
        )

    async def async_get_timetable_actual(self, target_date: date | None = None) -> dict[str, Any]:
        """Fetch the actual timetable for the week of the requested date."""
        if target_date is None:
            target_date = datetime.now().astimezone().date()

        return await self._async_request_json(
            "GET",
            TIMETABLE_ACTUAL_ENDPOINT,
            params={"date": target_date.isoformat()},
        )

    async def async_get_my_events(self, from_date: date | None = None) -> dict[str, Any]:
        """Fetch personal and class-related school events."""
        if from_date is None:
            from_date = datetime.now().astimezone().date() - timedelta(days=EVENTS_LOOKBACK_DAYS)

        return await self._async_request_json(
            "GET",
            EVENTS_MY_ENDPOINT,
            params={"from": from_date.isoformat()},
        )

    async def _async_request_token(self, payload: dict[str, str]) -> dict[str, Any]:
        """Request a login or refresh token."""
        try:
            async with asyncio.timeout(DEFAULT_TIMEOUT):
                response = await self._session.post(
                    f"{self._base_url}{LOGIN_ENDPOINT}",
                    headers={
                        "Accept": "application/json",
                        "Content-Type": "application/x-www-form-urlencoded",
                        "User-Agent": USER_AGENT,
                    },
                    data=payload,
                )
        except (asyncio.TimeoutError, aiohttp.ClientError) as err:
            raise BakalariConnectionError(
                f"Unable to connect to Bakalari at {self._base_url}"
            ) from err

        response_payload = await self._async_parse_response(response)

        if response.status >= 400:
            error_code = None
            error_description = ""
            if isinstance(response_payload, dict):
                error_code = response_payload.get("error")
                error_description = response_payload.get("error_description", "")
            if error_code == "invalid_grant":
                raise BakalariAuthenticationError(error_description or "Invalid credentials")
            raise BakalariApiError(
                f"Login failed with status {response.status}: "
                f"{error_code or response_payload or 'unknown error'}"
            )

        if not isinstance(response_payload, dict):
            raise BakalariApiError("Unexpected token response")

        return response_payload

    async def _async_request_json(
        self,
        method: str,
        path: str,
        *,
        data: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        retry_on_auth_error: bool = True,
    ) -> Any:
        """Perform an authenticated JSON request."""
        await self._async_ensure_access_token()

        headers = {
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
            "Authorization": f"Bearer {self._access_token}",
            "User-Agent": USER_AGENT,
        }
        try:
            async with asyncio.timeout(DEFAULT_TIMEOUT):
                response = await self._session.request(
                    method,
                    f"{self._base_url}{path}",
                    headers=headers,
                    data=data,
                    params=params,
                )
        except (asyncio.TimeoutError, aiohttp.ClientError) as err:
            raise BakalariConnectionError(
                f"Unable to fetch {path} from {self._base_url}"
            ) from err

        if response.status == 401:
            if retry_on_auth_error:
                _LOGGER.debug("Received 401 for %s, refreshing Bakalari tokens", path)
                self._access_token = None
                try:
                    await self.async_refresh_access_token()
                except BakalariAuthenticationError:
                    await self.async_login()
                return await self._async_request_json(
                    method,
                    path,
                    data=data,
                    params=params,
                    retry_on_auth_error=False,
                )
            raise BakalariAuthenticationError("Access token rejected by Bakalari")

        payload = await self._async_parse_response(response)

        if response.status >= 400:
            message = payload
            if isinstance(payload, dict):
                message = payload.get("Message") or payload.get("message") or payload
            raise BakalariApiError(
                f"Request to {path} failed with status {response.status}: {message}"
            )

        return payload

    async def _async_ensure_access_token(self) -> None:
        """Ensure the access token is present and still valid."""
        now = datetime.now(timezone.utc)
        if (
            self._access_token
            and self._access_token_expires_at
            and now < self._access_token_expires_at - timedelta(seconds=30)
        ):
            return

        if self._refresh_token:
            try:
                await self.async_refresh_access_token()
                return
            except BakalariAuthenticationError:
                _LOGGER.debug("Refresh token rejected, performing full Bakalari login")

        await self.async_login()

    async def _async_parse_response(self, response: aiohttp.ClientResponse) -> Any:
        """Parse a response body as JSON when possible."""
        if response.status == 204:
            return None

        text = await response.text()
        if not text:
            return None

        try:
            return await response.json(content_type=None)
        except (aiohttp.ContentTypeError, ValueError):
            return text

    def _store_tokens(self, token_payload: dict[str, Any]) -> None:
        """Store token data returned by Bakalari."""
        access_token = token_payload.get("access_token")
        refresh_token = token_payload.get("refresh_token")
        expires_in = int(token_payload.get("expires_in", 0))
        if not access_token:
            raise BakalariAuthenticationError("Missing access token in login response")

        self._access_token = access_token
        self._refresh_token = refresh_token
        if expires_in > 0:
            self._access_token_expires_at = datetime.now(timezone.utc) + timedelta(
                seconds=expires_in
            )
        else:
            self._access_token_expires_at = None
