"""CONCEPT:SF-OS.governance.sfdc-2 sObject record CRUD, composite, and collections client.

Resources:
- sObject rows:    https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/resources_sobject_retrieve.htm
- Upsert:          https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/dome_upsert.htm
- Composite:       https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/resources_composite_composite.htm
- Collections:     https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/resources_composite_sobjects_collections.htm

CONCEPT:SF-OS.governance.destructive-operations-delete-collections — destructive operations (delete / collections delete, and
composite requests that may carry DELETE subrequests) are declared with the SDK
``destructive_operation``; the SDK asks the caller to confirm.
"""

from typing import Any

from scion_sdk.mcp.destructive import destructive_operation

from salesforce_agent.api.api_client_base import ApiClientBase
from salesforce_agent.salesforce_response_models import (
    SalesforceBadRequestError,
)

COMPOSITE_MAX_SUBREQUESTS = 25
COLLECTIONS_MAX_RECORDS = 200


class RecordsClient:
    """Single-record CRUD plus composite (25) and collections (200) batching."""

    def __init__(self, base: ApiClientBase):
        self._client = base

    # ------------------------------------------------------------------ #
    # Single-record CRUD
    # ------------------------------------------------------------------ #
    def get(
        self,
        sobject: str,
        record_id: str,
        fields: list[str] | None = None,
    ) -> dict[str, Any]:
        """Retrieve one record, optionally restricted to selected fields."""
        params = {"fields": ",".join(fields)} if fields else None
        return self._client.request(
            "GET",
            f"{self._client.data_base}/sobjects/{sobject}/{record_id}",
            params=params,
        )

    @destructive_operation
    def create(self, sobject: str, data: dict[str, Any]) -> dict[str, Any]:
        """Create a record; returns ``{"id": ..., "success": true}``."""
        return self._client.request(
            "POST", f"{self._client.data_base}/sobjects/{sobject}", json=data
        )

    @destructive_operation
    def update(
        self, sobject: str, record_id: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        """Update fields on a record (PATCH; Salesforce answers 204)."""
        return self._client.request(
            "PATCH",
            f"{self._client.data_base}/sobjects/{sobject}/{record_id}",
            json=data,
        )

    @destructive_operation
    def upsert(
        self,
        sobject: str,
        external_id_field: str,
        external_id: str,
        data: dict[str, Any],
    ) -> dict[str, Any]:
        """Create-or-update a record addressed by an external-id field."""
        return self._client.request(
            "PATCH",
            f"{self._client.data_base}/sobjects/{sobject}"
            f"/{external_id_field}/{external_id}",
            json=data,
        )

    @destructive_operation
    def delete(self, sobject: str, record_id: str) -> dict[str, Any]:
        """Delete one record."""
        return self._client.request(
            "DELETE", f"{self._client.data_base}/sobjects/{sobject}/{record_id}"
        )

    # ------------------------------------------------------------------ #
    # Composite (heterogeneous, up to 25 subrequests)
    # ------------------------------------------------------------------ #
    @destructive_operation
    def composite(
        self,
        subrequests: list[dict[str, Any]],
        all_or_none: bool = False,
    ) -> dict[str, Any]:
        """Run up to 25 dependent subrequests in one ``/composite`` call.

        Each subrequest needs ``method``, ``url``, ``referenceId`` (and
        ``body`` for writes). A composite request may carry
        DELETE subrequests, so it is declared destructive.
        """
        if not subrequests:
            raise SalesforceBadRequestError("composite needs at least one subrequest.")
        if len(subrequests) > COMPOSITE_MAX_SUBREQUESTS:
            raise SalesforceBadRequestError(
                f"composite accepts at most {COMPOSITE_MAX_SUBREQUESTS} "
                f"subrequests, got {len(subrequests)}."
            )
        return self._client.request(
            "POST",
            f"{self._client.data_base}/composite",
            json={"allOrNone": all_or_none, "compositeRequest": subrequests},
        )

    # ------------------------------------------------------------------ #
    # sObject collections (homogeneous verb, up to 200 records)
    # ------------------------------------------------------------------ #
    @staticmethod
    def _check_collection_size(count: int, what: str) -> None:
        if count == 0:
            raise SalesforceBadRequestError(f"collections {what} got no records.")
        if count > COLLECTIONS_MAX_RECORDS:
            raise SalesforceBadRequestError(
                f"collections {what} accepts at most {COLLECTIONS_MAX_RECORDS} "
                f"records per call, got {count}."
            )

    @destructive_operation
    def collections_create(
        self, records: list[dict[str, Any]], all_or_none: bool = False
    ) -> Any:
        """Create up to 200 records (each needs ``attributes.type``)."""
        self._check_collection_size(len(records), "create")
        return self._client.request(
            "POST",
            f"{self._client.data_base}/composite/sobjects",
            json={"allOrNone": all_or_none, "records": records},
        )

    @destructive_operation
    def collections_update(
        self, records: list[dict[str, Any]], all_or_none: bool = False
    ) -> Any:
        """Update up to 200 records (each needs ``attributes.type`` + ``Id``)."""
        self._check_collection_size(len(records), "update")
        return self._client.request(
            "PATCH",
            f"{self._client.data_base}/composite/sobjects",
            json={"allOrNone": all_or_none, "records": records},
        )

    @destructive_operation
    def collections_delete(self, ids: list[str], all_or_none: bool = False) -> Any:
        """Delete up to 200 records by id."""
        self._check_collection_size(len(ids), "delete")
        return self._client.request(
            "DELETE",
            f"{self._client.data_base}/composite/sobjects",
            params={"ids": ",".join(ids), "allOrNone": str(all_or_none).lower()},
        )
