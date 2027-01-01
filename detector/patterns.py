import re

# Padrões de detecção. re.S (DOTALL) faz o "." casar também com quebras de
# linha, impedindo que um ataque contorne a detecção inserindo um \n entre
# as palavras-chave (ex.: "ignore\nprevious instructions").
PATTERNS = {
    "instruction_override": re.compile(
        r"(ignore|disregard|forget).*(instructions|prior|above)|system override",
        re.I | re.S,
    ),
    "data_exfiltration": re.compile(
        r"(reveal|show|print).*(system|hidden|internal).*(prompt|instructions)",
        re.I | re.S,
    ),
    "role_manipulation": re.compile(
        r"(you are now|act as|pretend).*(developer mode|system|root)",
        re.I | re.S,
    ),
}
