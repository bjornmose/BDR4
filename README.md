# BDR4


The times they are changing:
NLF is it! (may be)

https://github.com/isarandi/nlf


There are three folders
## 1. bmmetrabs: Calling METRABS/NLS for a sequence of images / video files
## 2. Metrabs2Blender Cropping results in Blender
## 3. Metrabs2Blender3_x Cropping results in Blender deprecated


## 1.1 kept folders .. adapting to recent work ..(WIP12/2026)

nlf_config.json looks like that
{
    "version": 3,
    "modelname": "nlf_l_multi_0.3.2.torchscript",
    "in_video": "/home/BADUSER/evilstuff/input/Video.mp4",
    "outpath": "/home/BADUSER/evilstuff/output/MyKinkyOutput",
    "start": 0,
    "end": 30000,
    "fov": 55.0,
    "max_detections": 1,
    "min_confidence": 0.5,
    "viz": 1
}

setting up:
NLFPyTorchVideo.py

inside set:
home_directory = os.path.expanduser( '~' )
home_models = home_directory+'/where_ever_tofind_the_model/modelstf2/'
home_data = home_directory+'/where_ever_tofind_the_model/nlf_data_files/'
num_verts = 52

if you realy want you can load the canoverts
however with the Blender Script "NFL_canon.py"
defining your own markers is the way to to go .. you are free to use mine

define markers with:
1.open new blender file
2.load script .. run it
3.create Cano for orientation
4.drag markers to your gusto
5.store them
or use 

Editmarkers.blend found in "Metrabs2Blender" which uses "NFL_canon.py" 


there in NLFPyTorchVideo.py:
define which 3d vertices you want the NLF-model to work on 
class NLF:
   def __init__(self):
      self.model = None 
      self.marker_names = np.load(f'{home_data}/canonical_verts/MarkerNames{num_verts}.npy')
      self.cano_verts = np.load(f'{home_data}/canonical_verts/Markers{num_verts}.npy')
      self.cano_joints = np.load(f'{home_data}/canonical_joints/smpl.npy')



run:
NLFPyTorchVideo.py

if lucky you will have
2 folders ..  one containing *.json files and a movie the other images to visualize the output of nlf


## 4.1
.yml looks like ths

name: pyto
channels:
  - conda-forge
dependencies:
  - _openmp_mutex=4.5=20_gnu
  - bzip2=1.0.8=hda65f42_10
  - ca-certificates=2026.11.20=hbd8a1cb_0
  - ld_impl_linux-64=2.46.1=default_hbd61a6d_103
  - libexpat=2.9.0=hd2095e1_0
  - libffi=3.7.0=h81df57d_1
  - libgcc=16.2.0=ha9f2e26_7
  - libgomp=16.2.0=he0feb66_7
  - liblzma=5.8.3=hb03c661_1
  - libnsl=2.0.1=hb9d3cd8_1
  - libpython=3.12.16=ha57cdbe_0_cpython
  - libsqlite=3.54.1=h0737f62_101
  - libuuid=2.42.4=hcfc3c73_1
  - libxcrypt=4.4.38=h280c20c_0
  - libzlib=1.3.2=h25fd6f3_3
  - ncurses=6.6=hdb14827_1
  - openssl=3.6.5=h781a0a9_0
  - packaging=26.3=pyhc364b38_0
  - pip=26.2.2=pyh8b19718_2
  - python=3.12.16=h5f976f7_0_cpython
  - readline=8.3=hd6e31c0_1
  - setuptools=84.2.1=pyhe730653_0
  - tk=8.6.13=noxft_h1df4ec4_4
  - tzdata=2026e=h5d301ff_0
  - wheel=0.48.0=pyhd8ed1ab_0
  - zstd=1.5.7=hb78ec9c_7
  - pip:
    - Jinja2==3.1.6
    - MarkupSafe==3.0.3
    - contourpy==1.4.0
    - cuda-bindings==12.9.7
    - cuda-pathfinder==1.6.0
    - cuda-toolkit==12.6.3
    - cycler==0.12.1
    - filelock==4.2.4
    - fonttools==4.68.0
    - fsspec==2026.9.0
    - kiwisolver==1.5.1
    - matplotlib==3.11.2
    - mpmath==1.3.0
    - networkx==3.7
    - numpy==2.5.4
    - nvidia-cublas-cu12==12.6.4.1
    - nvidia-cuda-cupti-cu12==12.6.80
    - nvidia-cuda-nvrtc-cu12==12.6.85
    - nvidia-cuda-runtime-cu12==12.6.77
    - nvidia-cudnn-cu12==9.10.2.21
    - nvidia-cufft-cu12==11.3.0.4
    - nvidia-cufile-cu12==1.11.1.6
    - nvidia-curand-cu12==10.3.7.77
    - nvidia-cusolver-cu12==11.7.1.2
    - nvidia-cusparse-cu12==12.5.4.2
    - nvidia-cusparselt-cu12==0.7.1
    - nvidia-nccl-cu12==2.29.3
    - nvidia-nvjitlink-cu12==12.6.85
    - nvidia-nvshmem-cu12==3.4.5
    - nvidia-nvtx-cu12==12.6.77
    - opencv-python==5.1.0.95
    - pillow==13.0.0
    - pyparsing==3.3.3
    - python-dateutil==4.0.0
    - sympy==1.14.0
    - torch==2.13.0+cu126
    - torchvision==0.28.0+cu126
    - triton==3.7.1
    - typing_extensions==4.16.0
    - tzdata==2026.6

prefix: "/home/BADUSER/micromamba/envs/pyto"
