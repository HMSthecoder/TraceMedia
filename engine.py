"""
TraceMedia – DWT-DCT Hybrid Invisible Watermark Engine
=======================================================
Implements a blind, frequency-domain watermark:
  1. RGB → YCbCr colour-space conversion
  2. 1-level 2-D Haar DWT on the Y (luminance) channel
  3. 8×8 block-wise 2-D DCT on the selected wavelet sub-band (LH)
  4. Mid-frequency coefficient modification using a PRNG-spread payload
  5. IDCT → IDWT → YCbCr → RGB reconstruction

Extraction is *blind* – only the master secret key is required.
"""

from __future__ import annotations

import hashlib
import io
import struct
from typing import Tuple

import cv2
import numpy as np
import pywt
from numpy.typing import NDArray
from scipy.fft import dctn, idctn


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _uid_to_bits(uid: int, length: int = 64) -> NDArray:
    """Convert an integer user-ID into a fixed-length binary array."""
    bits = np.array(
        [int(b) for b in format(uid, f"0{length}b")][-length:],
        dtype=np.int32,
    )
    return bits


def _bits_to_uid(bits: NDArray) -> int:
    """Recover the integer user-ID from a binary array."""
    bitstr = "".join(str(int(b)) for b in bits)
    return int(bitstr, 2)


def _generate_prn_sequence(key: str, length: int, seed_extra: int = 0) -> NDArray:
    """Deterministic pseudo-random ±1 sequence from a secret key."""
    h = hashlib.sha256(f"{key}:{seed_extra}".encode()).digest()
    seed = struct.unpack("<I", h[:4])[0]
    rng = np.random.RandomState(seed)
    return rng.choice([-1, 1], size=length).astype(np.float64)


def _add_redundancy(bits: NDArray, repeat: int = 7) -> NDArray:
    """Simple repetition-code ECC – each bit is repeated *repeat* times."""
    return np.repeat(bits, repeat)


def _decode_redundancy(bits: NDArray, repeat: int = 7) -> NDArray:
    """Majority-vote decoder for repetition-code ECC."""
    n = len(bits) // repeat
    decoded = np.zeros(n, dtype=np.int32)
    for i in range(n):
        chunk = bits[i * repeat : (i + 1) * repeat]
        decoded[i] = 1 if np.sum(chunk) > repeat // 2 else 0
    return decoded


# ---------------------------------------------------------------------------
# Core DWT-DCT Embedding
# ---------------------------------------------------------------------------

def _embed_channel(
    channel: NDArray,
    payload: NDArray,
    key: str,
    alpha: float = 50.0,
    block_size: int = 8,
) -> NDArray:
    """Embed *payload* into a single greyscale channel via DWT→DCT."""
    # 1. 1-level Haar DWT
    coeffs = pywt.dwt2(channel.astype(np.float64), "haar")
    cA, (cH, cV, cD) = coeffs  # LL, (LH, HL, HH)

    # We embed in the LH (horizontal-detail) sub-band
    sub = cH.copy()
    h, w = sub.shape
    bh, bw = h // block_size, w // block_size
    total_blocks = bh * bw

    # Expand payload with ECC repetition
    ecc_payload = _add_redundancy(payload)
    payload_len = len(ecc_payload)

    # Generate a PRNG spread sequence per payload bit
    prn = _generate_prn_sequence(key, total_blocks)

    # Embed: cycle payload across blocks
    idx = 0
    for bi in range(bh):
        for bj in range(bw):
            r0, c0 = bi * block_size, bj * block_size
            block = sub[r0 : r0 + block_size, c0 : c0 + block_size]
            dct_block = dctn(block, type=2, norm="ortho")

            # Target mid-frequency coefficient (4,3) inside the 8×8 block
            bit = ecc_payload[idx % payload_len]
            spread = prn[idx % len(prn)]
            # Additive embedding
            dct_block[4, 3] += alpha * spread * (1 if bit else -1)

            sub[r0 : r0 + block_size, c0 : c0 + block_size] = idctn(
                dct_block, type=2, norm="ortho"
            )
            idx += 1

    # 2. Inverse DWT
    watermarked = pywt.idwt2((cA, (sub, cV, cD)), "haar")
    # Trim to original size (DWT may pad)
    watermarked = watermarked[: channel.shape[0], : channel.shape[1]]
    return watermarked


def _extract_channel(
    channel: NDArray,
    payload_len: int,
    key: str,
    alpha: float = 50.0,
    block_size: int = 8,
    repeat: int = 7,
) -> NDArray:
    """Blind extraction from a single greyscale channel."""
    coeffs = pywt.dwt2(channel.astype(np.float64), "haar")
    _, (cH, _, _) = coeffs
    sub = cH.copy()

    h, w = sub.shape
    bh, bw = h // block_size, w // block_size
    total_blocks = bh * bw

    ecc_len = payload_len * repeat
    prn = _generate_prn_sequence(key, total_blocks)

    raw_bits: list[float] = []
    idx = 0
    for bi in range(bh):
        for bj in range(bw):
            r0, c0 = bi * block_size, bj * block_size
            block = sub[r0 : r0 + block_size, c0 : c0 + block_size]
            dct_block = dctn(block, type=2, norm="ortho")
            val = dct_block[4, 3] * prn[idx % len(prn)]
            raw_bits.append(val)
            idx += 1

    # Take enough bits then majority-vote decode
    raw = np.array(raw_bits[:ecc_len])
    detected = (raw > 0).astype(np.int32)
    decoded = _decode_redundancy(detected, repeat)
    return decoded


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

class WatermarkEngine:
    """High-level embed / extract API used by the Flask application."""

    def __init__(
        self,
        master_key: str,
        alpha: float = 50.0,
        block_size: int = 8,
        payload_bits: int = 64,
        jpeg_qf: int = 85,
    ):
        self.master_key = master_key
        self.alpha = alpha
        self.block_size = block_size
        self.payload_bits = payload_bits
        self.jpeg_qf = jpeg_qf

    # ---- EMBED ---------------------------------------------------------

    def embed(self, image_bytes: bytes, user_id: int) -> bytes:
        """
        Embed *user_id* into the image.

        Parameters
        ----------
        image_bytes : raw file bytes from the upload
        user_id     : integer user identifier

        Returns
        -------
        JPEG-encoded bytes of the watermarked image (EXIF stripped).
        """
        # Decode from memory buffer
        arr = np.frombuffer(image_bytes, dtype=np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        if img is None:
            raise ValueError("Unable to decode image")

        # RGB → YCrCb (OpenCV uses YCrCb ordering)
        ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb).astype(np.float64)
        Y, Cr, Cb = cv2.split(ycrcb)

        payload = _uid_to_bits(user_id, self.payload_bits)
        Y_wm = _embed_channel(Y, payload, self.master_key, self.alpha, self.block_size)

        ycrcb_wm = cv2.merge([Y_wm, Cr, Cb])
        bgr_wm = cv2.cvtColor(
            np.clip(ycrcb_wm, 0, 255).astype(np.uint8), cv2.COLOR_YCrCb2BGR
        )

        # Encode as JPEG (strips EXIF inherently) at the configured QF
        ok, buf = cv2.imencode(
            ".jpg", bgr_wm, [cv2.IMWRITE_JPEG_QUALITY, self.jpeg_qf]
        )
        if not ok:
            raise RuntimeError("JPEG encoding failed")
        return buf.tobytes()

    # ---- EXTRACT -------------------------------------------------------

    def extract(self, image_bytes: bytes) -> Tuple[int, float]:
        """
        Blind extraction – returns (user_id, confidence_ncc).

        Parameters
        ----------
        image_bytes : raw bytes of the suspect image

        Returns
        -------
        (user_id, ncc) where ncc ∈ [0, 1].
        """
        arr = np.frombuffer(image_bytes, dtype=np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        if img is None:
            raise ValueError("Unable to decode image")

        ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb).astype(np.float64)
        Y = ycrcb[:, :, 0]

        extracted = _extract_channel(
            Y, self.payload_bits, self.master_key, self.alpha, self.block_size
        )
        user_id = _bits_to_uid(extracted)
        return user_id, self._ncc(extracted)

    # ---- METRICS -------------------------------------------------------

    @staticmethod
    def psnr(original_bytes: bytes, watermarked_bytes: bytes) -> float:
        """Compute PSNR (dB) between two images given as raw bytes."""
        a = cv2.imdecode(np.frombuffer(original_bytes, np.uint8), cv2.IMREAD_COLOR)
        b = cv2.imdecode(np.frombuffer(watermarked_bytes, np.uint8), cv2.IMREAD_COLOR)
        if a is None or b is None:
            return 0.0
        # Resize b to match a if dimensions differ
        if a.shape != b.shape:
            b = cv2.resize(b, (a.shape[1], a.shape[0]))
        mse = np.mean((a.astype(np.float64) - b.astype(np.float64)) ** 2)
        if mse == 0:
            return float("inf")
        return 10 * np.log10(255.0 ** 2 / mse)

    @staticmethod
    def ssim(original_bytes: bytes, watermarked_bytes: bytes) -> float:
        """Simplified SSIM (mean over channels)."""
        from scipy.ndimage import uniform_filter
        a = cv2.imdecode(np.frombuffer(original_bytes, np.uint8), cv2.IMREAD_GRAYSCALE).astype(np.float64)
        b = cv2.imdecode(np.frombuffer(watermarked_bytes, np.uint8), cv2.IMREAD_GRAYSCALE).astype(np.float64)
        if a.shape != b.shape:
            b = cv2.resize(b, (a.shape[1], a.shape[0])).astype(np.float64)
        C1, C2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
        mu_a = uniform_filter(a, size=11)
        mu_b = uniform_filter(b, size=11)
        s_aa = uniform_filter(a * a, size=11) - mu_a * mu_a
        s_bb = uniform_filter(b * b, size=11) - mu_b * mu_b
        s_ab = uniform_filter(a * b, size=11) - mu_a * mu_b
        ssim_map = ((2 * mu_a * mu_b + C1) * (2 * s_ab + C2)) / (
            (mu_a ** 2 + mu_b ** 2 + C1) * (s_aa + s_bb + C2)
        )
        return float(np.mean(ssim_map))

    def _ncc(self, extracted: NDArray) -> float:
        """Normalised cross-correlation placeholder (vs uniform expectation)."""
        # With blind extraction we compute confidence as proportion of
        # non-zero-energy bits (higher = more confident).
        n = len(extracted)
        ones = np.sum(extracted)
        zeros = n - ones
        # Confidence heuristic: how far from 50/50 random noise
        return float(max(ones, zeros) / n)
