"""Shared validation utilities for tag operations."""
from typing import Iterable, List
from knowledge_management.models import Tag


def validate_and_normalize_tag_ids(tags: Iterable[int] | None) -> List[int]:
    """
    Validate and normalize tag IDs.

    Args:
        tags: Iterable of tag IDs or None

    Returns:
        List of validated integer tag IDs

    Raises:
        ValueError: If tags is not an iterable, any tag ID is None,
                    not an integer, or doesn't exist in DB
    """
    if tags is None:
        return []

    if not isinstance(tags, (list, tuple, set)):
        raise ValueError("tags must be an iterable of integers")

    tag_ids = []
    for idx, tid in enumerate(tags):
        if tid is None:
            raise ValueError("tag IDs cannot contain None")
        try:
            tag_ids.append(int(tid))
        except (TypeError, ValueError):
            raise ValueError(f"tag ID at position {idx} is not a valid integer")

    # 重複チェック
    if len(tag_ids) != len(set(tag_ids)):
        raise ValueError("tag IDs contain duplicates")

    # Verify all tag IDs exist
    existing_ids = set(Tag.objects.filter(id__in=tag_ids).values_list("id", flat=True))
    missing = [tid for tid in tag_ids if tid not in existing_ids]
    if missing:
        raise ValueError(f"Invalid tag IDs: {missing}")

    return tag_ids


def validate_is_active(raw_value) -> bool:
    """
    Validate and normalize is_active field (accepts bool or 0/1).

    Args:
        raw_value: Raw input value

    Returns:
        Boolean value

    Raises:
        ValueError: If value is not a boolean or 0/1
    """
    # Check bool first explicitly, since bool is a subclass of int in Python
    if isinstance(raw_value, bool):
        return raw_value
    elif isinstance(raw_value, int) and raw_value in (0, 1):
        return bool(raw_value)
    else:
        raise ValueError("is_active must be a boolean or 0/1")


def validate_display_order(raw_value) -> int:
    """
    Validate and normalize display_order field (0-9999).

    Args:
        raw_value: Raw input value

    Returns:
        Integer display order

    Raises:
        ValueError: If value is not an integer or out of range
    """
    try:
        order = int(raw_value)
    except (ValueError, TypeError):
        raise ValueError("display_order must be an integer")

    if order < 0 or order > 9999:
        raise ValueError("display_order must be between 0 and 9999 (inclusive)")

    return order
