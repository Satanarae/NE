import matplotlib.pyplot as plt
import mne

subjects = [1,2,3]
runs = [3]

for subj in subjects:
    files = mne.datasets.eegbci.load_data(subjects=[subj], runs=runs) 
    print(files)
    raws = [mne.io.read_raw_edf(f, preload=True) for f in files]
    raw = mne.concatenate_raws(raws)
    mne.datasets.eegbci.standardize(raw)

    events, event_id = mne.events_from_annotations(raw)


    epochs = mne.Epochs(
        raw, 
        events, 
        event_id=event_id, 
        tmin=-0.2, 
        tmax=0.5, 
        baseline=(None,0), 
        preload=True)
    
    raw.plot(
        n_channels=16,
        duration=10,
        scalings="auto",
        title=f"Subject {subj}",
        block=True,
    )

    

