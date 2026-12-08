"""Xác thực service-to-service và giới hạn payload cho AI chấm công."""

import math
import os
import secrets
from typing import List, Optional

EMBEDDING_DIMENSION = 512
DEFAULT_MAX_IMAGE_BASE64_CHARS = 8_000_000


def configured_api_key() -> Optional[str]:
    value = os.getenv("AI_SERVICE_API_KEY", "").strip()
    return value or None


def is_authorized(provided_key: Optional[str], expected_key: Optional[str] = None) -> bool:
    """Chưa đặt key thì giữ tương thích chuyển tiếp; đã đặt thì bắt buộc khớp."""
    expected = configured_api_key() if expected_key is None else expected_key
    if not expected:
        return True
    if not provided_key:
        return False
    return secrets.compare_digest(provided_key, expected)


def max_image_base64_chars() -> int:
    raw = os.getenv("AI_MAX_IMAGE_BASE64_CHARS", "").strip()
    if not raw:
        return DEFAULT_MAX_IMAGE_BASE64_CHARS
    try:
        value = int(raw)
    except ValueError:
        return DEFAULT_MAX_IMAGE_BASE64_CHARS
    return value if value > 0 else DEFAULT_MAX_IMAGE_BASE64_CHARS


def validate_image_base64(value: str) -> str:
    if not value:
        raise ValueError("image_base64 không được để trống")
    if len(value) > max_image_base64_chars():
        raise ValueError("image_base64 vượt quá kích thước cho phép")
    return value


def validate_embedding(value: List[float]) -> List[float]:
    if len(value) != EMBEDDING_DIMENSION:
        raise ValueError(f"embedding phải có đúng {EMBEDDING_DIMENSION} phần tử")
    if any(not math.isfinite(item) for item in value):
        raise ValueError("embedding chứa giá trị không hữu hạn")
    return value


def cors_origins() -> List[str]:
    raw = os.getenv("AI_CORS_ORIGINS", "").strip()
    if not raw:
        return []
    return [origin.strip() for origin in raw.split(",") if origin.strip()]
