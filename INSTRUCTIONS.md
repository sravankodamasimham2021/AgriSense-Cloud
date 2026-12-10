# AgriSense Cloud (merged) - instructions, start to finish

Status: all code is written. Everything runs on SYNTHETIC data until you do Parts 2-3.
Report only metrics from real runs. Sensors are simulated.

## Part 0 - Install once (Windows)
Python 3.10-3.12 (tick "Add to PATH"). Google Cloud CLI + Git for Windows (only for Part 5).

## Part 1 - Run locally (30 min)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python train_and_save.py          # trains all models on synthetic data, prints metrics
    streamlit run app.py              # web app  -> http://localhost:8501
    uvicorn api:app --reload          # API      -> http://127.0.0.1:8000/docs
    pytest tests                      # optional
New in the merge: pages "Satellite NDVI" and "Sensors (simulated)", endpoints /ndvi and /sensor/simulate.

## Part 2 - Real tabular data (crop, yield)
Put real files in data/ (never overwritten), then rerun `python train_and_save.py`:
- crop_recommendation.csv: N,P,K,temperature,humidity,ph,rainfall,label  (Kaggle "Crop Recommendation Dataset")
- soil_weather_yield.csv: field_id,nitrogen,phosphorus,potassium,rainfall,temperature,humidity,ph,yield_kg_ha
- ndvi_timeseries.csv: field_id,day,ndvi  (field_id matches the yield file; NDVI from Part 4)
Real yield data is the hard one: use government/state yield statistics joined with weather and soil. If you cannot,
keep synthetic yield and call it "simulated" in your report.

## Part 3 - Real image models (free Colab GPU, ~1 hour)
1. colab.research.google.com > upload notebooks/AgriSense_Colab_Training.ipynb
2. Runtime > Change runtime type > T4 GPU > Run all. Note the validation accuracies it prints (your real numbers).
3. Unzip the downloaded agrisense_image_models.zip into models/ (overwrites leaf_cnn.keras, landcover_cnn.keras; adds image_meta.json).
4. python merge_image_meta.py     (updates class lists and metrics, keeps yield/crop settings)
5. Restart the app. Real PlantVillage leaf photos and EuroSAT tiles now give meaningful answers.
Alternative on your own PC with downloaded datasets: python train_real_images.py --data <folder> --name leaf --epochs 8
Note: PlantVillage classes are crop+disease names (38 classes); EuroSAT has 10 land-cover classes.

## Part 4 - Satellite NDVI (Earth Engine)
1. Register a Google Cloud project for Earth Engine (earthengine.google.com, student/non-commercial).
2. earthengine authenticate
3. set GEE_PROJECT=your-project-id   (then restart the app/API)
4. Use the "Satellite NDVI" page or GET /ndvi?lat=..&lon=..  To feed the yield model, collect NDVI over a season per field
   into ndvi_timeseries.csv (field_id,day,ndvi) and retrain.

## Part 5 - Deploy to Google Cloud
1. Create a Google Cloud project, enable billing, set a budget alert (check Cloud Run, BigQuery, Storage pricing).
2. gcloud auth login
3. Models trained (Parts 1-3). In Git Bash from the project folder:
       PROJECT=your-project-id REGION=asia-south1 ./deploy/deploy.sh
   Creates the bucket, uploads models/, creates BigQuery tables, deploys agrisense-api and agrisense-dashboard (2 GiB each).
4. If the services cannot read the bucket / write BigQuery, grant their service account
   "Storage Object Viewer" and "BigQuery Data Editor" in IAM.
5. Optional: run jobs/sensor_job.py as a Cloud Run Job + Cloud Scheduler (env BQ_SENSOR_TABLE=project.agrisense.sensors).
6. After your demo, delete both Cloud Run services and the bucket to stop charges.

## Part 6 - Report / viva checklist
- Quote real metrics only (yield MAE/RMSE/R2, crop accuracy, leaf and land-cover accuracy from Colab).
- State which data is real and which is simulated. Keep the with/without-NDVI comparison, meaningful only on real data.
- Never commit keys, .env or credentials.

## Troubleshooting
- "No module named tensorflow": use Python 3.10-3.12.   - "Models not found": run python train_and_save.py.
- Cloud Run out of memory: raise --memory to 4Gi in deploy/deploy.sh.   - Deploy errors: send them to Claude.
