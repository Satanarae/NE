import matplotlib.pyplot as plt
import mne

subjects = [1,2,3]
runs = [1,3]

for subj in subjects:
    files = files = mne.datasets.eegbci.load_data(subjects=[subj], runs=runs) 
    raws = [mne.io.read_raw_edf(f, preload=True) for f in files]
    raw = mne.concatenate_raws(raws)
    mne.datasets.eegbci.standardize(raw)

    raw.plot(
        n_channels=16,
        duration=10,
        scalings="auto",
        title=f"Subject {subj}",
        block=True,
    )

