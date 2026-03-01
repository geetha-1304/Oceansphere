import sys
if 'main' in sys.modules:
    del sys.modules['main']
import main
print('module path', main.__file__)
for name in sorted(dir(main)):
    print(name)