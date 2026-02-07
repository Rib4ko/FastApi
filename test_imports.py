import sys
sys.path.insert(0, '.venv/Lib/site-packages')
import imagekitio
print("ImageKit attributes:", dir(imagekitio))
print("\nImageKit class:", imagekitio.ImageKit)

# Try to find upload-related classes
try:
    import imagekitio.models
    print("\nimagekitio.models:", dir(imagekitio.models))
except:
    print("\nimagekitio.models doesn't exist")

# Check upload_file parameters
print("\nImageKit.upload_file signature:")
import inspect
print(inspect.signature(imagekitio.ImageKit.upload_file))
