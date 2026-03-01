try:
    import main
    print("Imported main successfully")
    print("Has app?", hasattr(main, 'app'))
    if hasattr(main, 'app'):
        print("app type:", type(main.app))
    else:
        print("Available attributes:", [x for x in dir(main) if not x.startswith('_')])
except Exception as e:
    import traceback
    print("ERROR during import:")
    traceback.print_exc()
