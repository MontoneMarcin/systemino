"""One command for the whole deterministic half of the pipeline:

    python3 scripts/run.py brands/<slug>            tokens, storefront, instructions, verify
    python3 scripts/run.py brands/<slug> --shots    the same, then screenshots (needs Playwright)
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import validate, build_tokens, build_storefront, build_instructions, verify

def main():
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    d = sys.argv[1]
    errs = validate.check(d)
    if errs: raise SystemExit('brand.json is not ready:\n  ' + '\n  '.join(errs))
    build_tokens.main(d); build_storefront.build(d); build_instructions.build(d)
    code = verify.main(d)
    if '--shots' in sys.argv:
        import asyncio, screenshots
        try: asyncio.run(screenshots.run(d))
        except Exception as e: print('screenshots skipped:', str(e).splitlines()[0])
    sys.exit(code)

if __name__ == '__main__':
    main()
