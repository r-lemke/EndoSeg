import numpy as np
import nibabel as nib
from pathlib import Path
from PIL import Image

nifti_file = Path(r"data/UT-EndoMRI/D2_TCPW/D2-000/D2-000_T1.nii.gz")
output = Path("data/UT-EndoMRI/D2_converted/D2-000/D2-000_T1")

def log_nifti(input: Path):
    target = nib.load(input).get_fdata()
    print(target)
    return None

def save_nifti_as_png(nifti_file: Path, output: Path)->None:
    vol = nib.load(nifti_file).get_fdata()
    output.mkdir(exist_ok=True, parents=True)
    for i in range(vol.shape[2]):
        sl = vol[:, :, i].astype(np.float32)
        # per-slice min-max normalize to [0,1]  
        sl = (sl - sl.min()) / (sl.max() - sl.min() + 1e-8)  
        img = Image.fromarray((sl * 255).astype(np.uint8)).convert("RGB") 
        output_folder = output
        img.save(output/ f"D2-002_T1_{i:04d}.png")

if __name__=="__main__":
    save_nifti_as_png(nifti_file=nifti_file, output=output)
    #log_nifti(nifti_file)
