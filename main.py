import os

ENTRY = "In 2030, landlords will advertise 'human neighbors' as a luxury feature, and tenants will pay extra for walls that never apologize when you sneeze."
LIMIT = 180

def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")

if __name__ == "__main__":
    main()
