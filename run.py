"""
TraceMedia – Entry Point
=========================
Run with:  python run.py
"""

from app import create_app

app = create_app()

if __name__ == "__main__":
    from waitress import serve
    print("=" * 60)
    print("  TraceMedia – Content Provenance System")
    print("  Running on http://127.0.0.1:5000")
    print("=" * 60)
    print("  Default accounts:")
    print("    admin / admin123   (administrator)")
    print("    demo  / demo123    (regular user)")
    print("=" * 60)
    serve(app, host="0.0.0.0", port=5000)
