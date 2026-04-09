from typing import List, Tuple, Set


def generate_kgrams(text: str, k: int) -> List[str]:
    if len(text) < k:
        return []
    return [text[i:i + k] for i in range(len(text) - k + 1)]


def simple_hash(s: str, base: int = 257, mod: int = 10**9 + 7) -> int:
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % mod
    return h


def hash_kgrams(kgrams: List[str]) -> List[int]:
    return [simple_hash(kg) for kg in kgrams]


def winnowing(hashes: List[int], window_size: int) -> List[Tuple[int, int]]:
    """
    Returns list of (hash_value, position) as fingerprints.
    Pick minimum hash in each window.
    """
    if not hashes:
        return []

    if window_size <= 0:
        raise ValueError("window_size must be > 0")

    if len(hashes) <= window_size:
        min_hash = min(hashes)
        pos = hashes.index(min_hash)
        return [(min_hash, pos)]

    fingerprints = []
    last_pos = -1

    for i in range(len(hashes) - window_size + 1):
        window = hashes[i:i + window_size]
        min_hash = min(window)

        # choose rightmost minimum in the window
        relative_positions = [j for j, val in enumerate(window) if val == min_hash]
        pos_in_window = relative_positions[-1]
        absolute_pos = i + pos_in_window

        if absolute_pos != last_pos:
            fingerprints.append((min_hash, absolute_pos))
            last_pos = absolute_pos

    return fingerprints


def fingerprint_text(text: str, k: int = 5, window_size: int = 4) -> List[Tuple[int, int]]:
    kgrams = generate_kgrams(text, k)
    hashes = hash_kgrams(kgrams)
    return winnowing(hashes, window_size)


def fingerprint_set(text: str, k: int = 5, window_size: int = 4) -> Set[int]:
    fps = fingerprint_text(text, k, window_size)
    return {h for h, _ in fps}