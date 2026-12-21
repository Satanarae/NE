import matplotlib.pyplot as plt
import mne

files = mne.datasets.eegbci.load_data(subjects=1, runs=[3])
raw = mne.io.read_raw_edf(files[0], preload=True)
raw.filter(1.0, 40.0, verbose=False)

fig = raw.plot_psd(fmax=40, show=False)
plt.show()