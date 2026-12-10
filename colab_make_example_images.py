# Run this in Google Colab (a CPU runtime is fine). It creates examples_images.zip with sample leaf photos and
# satellite tiles. Unzip it into your project's merged folder so you get merged\examples\leaf and merged\examples\landcover.
# The images come from the same public datasets the models were trained on, so they show the models working,
# but they are not a fair accuracy test.
!pip install -q kagglehub tifffile
import os, glob, random, numpy as np, tifffile, kagglehub
from PIL import Image

random.seed(1)
OUT = "/content/examples"
os.makedirs(f"{OUT}/leaf", exist_ok=True)
os.makedirs(f"{OUT}/landcover", exist_ok=True)

# ---- leaf photos (PlantVillage)
root = kagglehub.dataset_download("abdallahalidev/plantvillage-dataset")
data_dir = next(dp for dp, dn, fn in os.walk(root) if os.path.basename(dp) == "color")
classes = sorted(d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d)))
WANTED = [("Tomato", "healthy"), ("Tomato", "Early_blight"), ("Tomato", "Late_blight"), ("Potato", "Late_blight"),
          ("Apple", "scab"), ("Corn", "rust"), ("Grape", "Black_rot"), ("Strawberry", "scorch")]
for crop, disease in WANTED:
    match = [c for c in classes if crop.lower() in c.lower() and disease.lower() in c.lower()]
    if not match:
        print("not found:", crop, disease)
        continue
    cls = match[0]
    files = sorted(glob.glob(f"{data_dir}/{cls}/*"))
    for i, f in enumerate(random.sample(files, 3), 1):
        Image.open(f).convert("RGB").save(f"{OUT}/leaf/{cls}__{i}.jpg", quality=92)
    print("leaf", cls)

# ---- satellite tiles (EuroSAT, converted from the 13-band files to RGB)
src = kagglehub.dataset_download("apollo2506/eurosat-dataset")
base = os.path.join(src, "EuroSATallBands")
for c in sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))):
    files = sorted(glob.glob(f"{base}/{c}/*.tif"))
    for i, f in enumerate(random.sample(files, 3), 1):
        a = tifffile.imread(f).astype("float32")
        if a.shape[0] == 13:
            a = a.transpose(1, 2, 0)
        rgb = np.clip(a[:, :, [3, 2, 1]] / 3000.0, 0, 1) * 255
        Image.fromarray(rgb.astype("uint8")).resize((128, 128)).save(f"{OUT}/landcover/{c}__{i}.png")
    print("landcover", c)

!cd /content && zip -qr examples_images.zip examples
from google.colab import files
files.download("/content/examples_images.zip")
