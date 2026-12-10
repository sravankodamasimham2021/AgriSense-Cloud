[![Live Demo](https://img.shields.io/badge/Live_Demo-Streamlit-red?style=for-the-badge&logo=streamlit)](https://agrisense-cloud.streamlit.app/)

# AgriSense Cloud - run it on your own computer

A web app and REST API that predict crop yield (soil + weather + satellite NDVI), recommend a
crop, detect leaf disease from a photo, and classify land cover from a satellite patch.
Everything runs locally; no data leaves your machine.

## 1. Install (once)

You need **Python 3.10, 3.11 or 3.12** (TensorFlow does not support newer versions yet).

```bash
cd agrisense_local

# create an isolated environment
python -m venv venv
#   Windows:      venv\Scripts\activate
#   macOS/Linux:  source venv/bin/activate

pip install -r requirements.txt
```

## 2. Train the models (once, about 1-2 minutes)

```bash
python train_and_save.py
```

This creates `data/` (synthetic datasets) and `models/` (trained models), and prints the accuracy of each model.

## 3. Run it

**Web app** (forms, CSV upload, image upload):

```bash
streamlit run app.py
```

It opens at http://localhost:8501

**REST API** (the endpoints from the project report):

```bash
uvicorn api:app --reload
```

Interactive docs at http://127.0.0.1:8000/docs. Example calls:

```bash
curl -X POST http://127.0.0.1:8000/predict-yield -H "Content-Type: application/json" \
  -d '{"nitrogen":80,"phosphorus":45,"potassium":45,"rainfall":900,"temperature":26,"humidity":65,"ph":6.5,"ndvi_mean":0.5,"ndvi_peak":0.7,"ndvi_slope":0}'

curl -X POST http://127.0.0.1:8000/recommend-crop -H "Content-Type: application/json" \
  -d '{"N":60,"P":45,"K":45,"temperature":26,"humidity":65,"ph":6.5,"rainfall":1200}'

curl -X POST http://127.0.0.1:8000/detect-disease -F "file=@leaf.jpg"
curl -X POST http://127.0.0.1:8000/field-landcover -F "file=@patch.png"
```

## Important: synthetic data vs real data

The datasets created by `train_and_save.py` are **synthetic** (they mimic the structure of the real
ones). Accuracy numbers on them are not real-world numbers, and the image models only understand the
synthetic samples - **a real leaf photo gives a meaningless answer until you retrain on real images.**

### Use your real tabular data
Put these files in `data/` (they are never overwritten once present), then run `python train_and_save.py`:

| File | Columns |
|---|---|
| `soil_weather_yield.csv` | `field_id, nitrogen, phosphorus, potassium, rainfall, temperature, humidity, ph, yield_kg_ha` |
| `ndvi_timeseries.csv` | `field_id, day, ndvi` (one row per field per date; `field_id` must match the file above) |
| `crop_recommendation.csv` | `N, P, K, temperature, humidity, ph, rainfall, label` |

### Use real images (PlantVillage, EuroSAT, your own photos)
Download the dataset from Kaggle and point the script at the folder that has one sub-folder per class:

```bash
python train_real_images.py --data path/to/PlantVillage --name leaf      --epochs 8
python train_real_images.py --data path/to/EuroSAT      --name landcover --epochs 8
```

This uses MobileNetV2 transfer learning (it downloads the ImageNet weights on first run, so it needs
internet). The app and API pick up the new model automatically. Add `--weights none` to train from
scratch offline, or `--size 224` for higher resolution.

## Files

| File | Purpose |
|---|---|
| `train_and_save.py` | trains and saves every model (`--force-synthetic` regenerates the demo data) |
| `train_real_images.py` | trains the image models on real photos |
| `app.py` | Streamlit web app |
| `api.py` | FastAPI REST service |
| `common.py` | shared model-loading and prediction code |
| `generate_data.py`, `generate_images.py` | synthetic data generators |
| `preprocessing.py`, `ndvi.py` | imputation / outlier clipping / scaling, and NDVI computation |

## Troubleshooting

- **`No module named tensorflow`** - you are on an unsupported Python version; use 3.10-3.12.
- **`Models not found`** - run `python train_and_save.py` first.
- **Port already in use** - `streamlit run app.py --server.port 8502` or `uvicorn api:app --port 8001`.
- **Apple Silicon Mac** - `pip install tensorflow` works from TensorFlow 2.16 onward; no extra packages needed.
