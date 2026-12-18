#!/usr/bin/env python3
#
#Author: bjornmose
#copyright (c) 2024-now, bjornmose, All rights reserved.
#license: see LICENSE file in the root directory of this source tree.
#
#


#to do:
# 
# variable number of vertices and joints
# my personal workflow does not require joints, but the code could be modified to handle variable numbers of vertices and joints based on the model used. 
# for the number and of vertices i use my own blender file (Edit_Markers.blend) to generate the marked vertices and marker names.
# The number of joints is fixed to 24 for the SMPL model, but could be made variable if needed.
#  
#    


print('Loading libraries')
import os
import numpy as np
import cv2
import json
from Job_ioNLF_PY_torch import Job_io, skeleton

#import torchvision  # Must import this for the model to load without error
print('Loading torch')
import torch
print('Loading torchvision.transforms.v2')
from torchvision.transforms import v2 as transforms2


home_directory = os.path.expanduser( '~' )
home_models = home_directory+'/sambashare/modelstf2/'
home_data = home_directory+'/sambashare/nlf_data_files/'
num_verts = 52

cs_joints3d_pat='joints3d_{}'
cs_vertices3d_pat ='vertices3d_{}'
cs_OutputPat = '/NLFdata{0:04d}.json'
cs_configVersion = 3
cs_jobresults = '/NLF_results.json'


class NLF:
   def __init__(self):
      self.model = None 
      self.marker_names = np.load(f'{home_data}/canonical_verts/MarkerNames{num_verts}.npy')
      self.cano_verts = np.load(f'{home_data}/canonical_verts/Markers{num_verts}.npy')
      self.cano_joints = np.load(f'{home_data}/canonical_joints/smpl.npy')
      self.cano_all = np.concatenate([self.cano_verts, self.cano_joints], axis=0 )
      self.num_verts = self.cano_verts.shape[0]
      self.num_joints = self.cano_joints.shape[0]
      self.in_video = None
      self.video = None
      self.video_length = -1
      self.start = 0
      self.end = -1
      self.outpath = None
      self.model_path = None
      self.modelname = None
      self.raw_image = None
      self.fov = 55.0  # Field of view in degrees
      self.max_detections = 1  # Maximum number of detections to consider
      self.min_confidence = 0.5  # Minimum confidence threshold for detections 
      self.outpathViz = None  # Path for visualized output images
      self.viz = 0
      self.vizSkeleton = 0
      self.config_version = cs_configVersion  # Configuration version

   def load_config(self, config_path):
      with open(config_path, 'r') as f:
         config = json.load(f)
      self.config_version = config.get('version', 0)
      self.modelname = config.get('modelname')
      self.model_path = home_models + self.modelname
      self.fov = config.get('fov', 55.0)
      self.max_detections = config.get('max_detections', 1)
      self.min_confidence = config.get('min_confidence', 0.5)
      self.in_video = config.get('in_video')
      self.outpath = config.get('outpath')
      self.outpathViz = self.outpath + 'viz'
      self.outpathPacked = self.outpath + 'Packed'
      os.makedirs(self.outpath, exist_ok=True)
      os.makedirs(self.outpathViz, exist_ok=True)
      os.makedirs(self.outpathPacked, exist_ok=True)
      self.start = config.get('start', 0)
      self.end = config.get('end', -1)
      self.viz = config.get('viz', 0) 

   def writesample_config(self, config_path):   
      config = {
         'version': cs_configVersion,
         'modelname': 'nlf_l_multi.torchscript',
         'in_video': 'input/video.mp4',
         'outpath': 'output/',
         'start': 0,
         'end': -1,
         'fov': 55.0,
         'max_detections': 1,
         'min_confidence': 0.5,
         'viz': 0
      }
      with open(config_path, 'w') as f:
         json.dump(config, f, indent=4)
      print(f"Sample configuration written to {config_path}")

   def load_model(self):
      if self.model_path is None:
         raise ValueError("Model path not set. Please set model_path before loading the model.")
      else: 
         self.model = torch.jit.load(self.model_path).cuda().eval()

   def load_image(self, image_path):
      cvImg = cv2.imread(image_path)
      self.raw_image = cvImg
      return cvImg  
   
   def open_video(self, video_path):
      cap = cv2.VideoCapture(video_path)
      self.video_length = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) - 1
      self.video = cap

   def read_video_frame(self, frame_index):
      if self.video is None:
         raise ValueError("Video not opened. Call open_video() first.")
      else:       
         # Extract the frame
         self.video.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
         ret, cvImg = self.video.read()
      return cvImg
   
   def transform_image(self, cvImg):
      cvImg = cv2.cvtColor(cvImg, cv2.COLOR_BGR2RGB)
      transImg = transforms2.Compose([
         transforms2.ToImage(),
         #transforms2.ToDtype(torch.uint8, scale=True)
         ])
      imgv2 = transImg(cvImg)
      image = imgv2.cuda()
      return image
   
   def run_inference(self, image):
      with torch.inference_mode(), torch.device('cuda'):
         tcano_all = torch.tensor(self.cano_all, dtype=torch.float32)
         weights = self.model.get_weights_for_canonical_points(tcano_all)
         pred = self.model.detect_poses(image, weights,default_fov_degrees=self.fov, max_detections=self.max_detections, detector_threshold=self.min_confidence)

      return pred
   
   def print_results(self, pred):
      p3d = pred['poses3d'][0].numpy(force=True)
      T1,T2 = torch.split(pred['poses3d'][0], [self.num_verts,24],dim=-2)
      vertices = T1.numpy(force=True)
      joints   = T2.numpy(force=True)
      #swap y z 
      poses3d = vertices
      poses3d[..., 1], poses3d[..., 2] = poses3d[..., 2], -poses3d[..., 1]
      poses3d = joints
      poses3d[..., 1], poses3d[..., 2] = poses3d[..., 2], -poses3d[..., 1]
      print('vertices',vertices)            
      print('joints',joints)

   def print_boxes(self, pred):
      boxes = pred['boxes'].numpy(force=True)
      print('boxes', boxes)   

   def close_video(self):
      if self.video is not None:
         self.video.release()
         self.video = None

   def DumpNLFjson(self,pred,frame,pat):
    name=pat.format(frame)
    #print('<-out',name, end =" " )
    with open(name, 'w', encoding='utf-8') as jf:
        jdata = {}
        jdata['version'] = 3
        jdata['boxes'] = []
        jdata['markers'] = []
        marker_names = self.marker_names
        boxes = pred['boxes'].numpy(force=True)

        for x, y, w, h in boxes[:, :4]:
          jdata['boxes'].append([x.astype(float),y.astype(float),w.astype(float),h.astype(float)])
          
        for mark in marker_names:
          jdata['markers'].append(mark.astype(str))

        for n in range(len(boxes)):
            verticeskey = cs_vertices3d_pat.format(n)
            T1,T2 = torch.split(pred['poses3d'][n], [self.num_verts,self.num_joints],dim=-2)
            vertices = T1.numpy(force=True)
            #joints   = T2.numpy(force=True)
            jdata[verticeskey] = []
            # rotate
            if (True):
               vertices[..., 1], vertices[..., 2] = vertices[..., 2], -vertices[..., 1]
               #joints[..., 1], joints[..., 2] = joints[..., 2], -joints[..., 1]
            for vert,mark in zip(vertices,marker_names):
               jdata[verticeskey].append([mark.astype(str),vert[0].astype(float) ,vert[1].astype(float) , vert[2].astype(float)])   


        json.dump(jdata, jf, ensure_ascii=False, indent=4)
        jf.close()

   def vizualize_results(self,frame_index, pred):
      boxes = pred['boxes'].numpy(force=True)
      cvImg = self.raw_image.copy()
      for x, y, w, h in boxes[:, :4]:
         cv2.rectangle(cvImg, (int(x), int(y)), (int(x + w), int(y + h)), (0, 255, 0), 2)
      for n in range(len(boxes)):
         T1,T2 = torch.split(pred['poses2d'][n], [self.num_verts,self.num_joints],dim=-2)
         vertices = T1.numpy(force=True)
         if (self.vizSkeleton):
            joints   = T2.numpy(force=True)
            joint_edges = self.model.per_skeleton_joint_edges['smpl_24']
            jedges = joint_edges.numpy(force=True)
            for i_start, i_end in jedges:
               pt1 = tuple(joints[i_start].astype(int))
               pt2 = tuple(joints[i_end].astype(int)) 
               cv2.line(cvImg, pt1, pt2, (255, 0, 0), 1)

         for  vert in vertices:
            pt = tuple(vert.astype(int))
            cv2.circle(cvImg, pt, 2, (0, 0, 255), -1)


      cv2.imwrite(self.outpathViz + f'/Image{frame_index:04d}.png', cvImg)

   def process_video(self):
      _skipped_frames = 0
      self.open_video(self.in_video)
      print("Video:", self.in_video, "Number of frames: ", self.video_length)
      if self.end == -1 or self.end > self.video_length:
         self.end = self.video_length
      if  self.start < 0 or self.start >= self.video_length:
         self.start = 0
      self.writeJobInfo(self.outpath+"/jobinfo.json")
      print(f"Processing frames from {self.start} to {self.end}",end="")
      Start_time = cv2.getTickCount()
      frequency = cv2.getTickFrequency()
      for frame_index in range(self.start, self.end + 1):
         if os.path.exists(self.outpath + cs_OutputPat.format(frame_index)):
            _skipped_frames += 1
            continue 
         prog = (frame_index - self.start) / (self.end - self.start + 1) * 100
         print(f"\rProcessing frame {frame_index}/{self.start}-{self.end} ({prog:.2f}%)", end="")
         cvImg = self.read_video_frame(frame_index)
         if cvImg is None:
            print(f"Error: Could not read frame {frame_index}.")
            continue
         self.raw_image = cvImg
         image = self.transform_image(cvImg)
         pred = self.run_inference(image)
         self.DumpNLFjson(pred, frame_index, self.outpath + cs_OutputPat)
         if self.viz:
            self.vizualize_results(frame_index, pred) 
         End_time = cv2.getTickCount()
         elapsed_time = (End_time - Start_time) / frequency
         fps = (frame_index - (self.start + _skipped_frames) + 1) / elapsed_time
         time_remaining = (self.end - frame_index) / fps
         print(f" - Time: {elapsed_time:.2f}s - FPS: {fps:.2f} - Remaining: {time_remaining:.2f}s", end="")
      self.close_video()
      if _skipped_frames > 0:
         print(f"\nSkipped {_skipped_frames} frames that were already processed.")
      self.collect_and_write_results(self.outpathPacked + cs_jobresults)
      if self.viz:
         self.makeVideofromViz()
      print("Processing complete. Output saved to:", self.outpath)

   def writeJobInfo(self, filename):
      with open(filename, 'w', encoding='utf-8') as jf:
         jdata = {}
         jdata['version'] = 3
         jdata['modelname'] = self.modelname
         jdata['in_video'] = self.in_video
         jdata['start'] = self.start
         jdata['end'] = self.end 
         json.dump(jdata, jf, ensure_ascii=False, indent=4)
      jf.close()

   def makeVideofromViz(self):
      # Create a video from the visualized images
      print("Creating video from visualized images...")
      image_folder = self.outpathViz
      video_name = self.outpathPacked + '/VIZ_video.mp4'
      if os.path.exists(video_name):
         print(f"Existing video found: {video_name}")
         print("Please remove or rename the existing video before creating a new one.")
         return
      images = [img for img in os.listdir(image_folder) if img.endswith(".png")]
      images.sort()  # Ensure the images are in the correct order

      if not images:
         print("No images found in the visualization folder.")
         return

      # Get the size of the first image
      frame = cv2.imread(os.path.join(image_folder, images[0]))
      height, width, layers = frame.shape

      # Define the codec and create VideoWriter object
      fourcc = cv2.VideoWriter_fourcc(*'mp4v')
      out = cv2.VideoWriter(video_name, fourcc, 30.0, (width, height))

      for image in images:
         print(f"\rAdding {image} to video...",end= "" )
         img_path = os.path.join(image_folder, image)
         frame = cv2.imread(img_path)
         out.write(frame)

      out.release()
      print(f"Video saved as {video_name}")

   def collect_results(self):
      # Collect results from all JSON files in the output directory
      results = {}
      results['version'] = 4
      results['modelname'] = self.modelname
      results['in_video'] = self.in_video
      results['start'] = self.start
      results['end'] = self.end
      results['markers'] = []
      results['restpos'] = []  

      for mark in self.marker_names:
         results['markers'].append(mark.astype(str))

      _scale=1000.
      for vert,mark in zip(self.cano_verts,self.marker_names):
         results['restpos'].append([mark.astype(str),_scale*vert[0].astype(float) ,_scale*vert[1].astype(float) , _scale*vert[2].astype(float)])   


      for frame_index in range(self.start, self.end + 1):
         print(f"\rCollecting results for frame {frame_index}/{self.start}-{self.end}", end="")
         json_file = self.outpath + cs_OutputPat.format(frame_index)
         if os.path.exists(json_file):
            with open(json_file, 'r', encoding='utf-8') as jf:
               try:
                  jdata = json.load(jf)
                  del jdata['markers'] # Remove the 'markers' key from individual frame data
               except json.JSONDecodeError:
                  print(f"Error decoding JSON from {json_file}")
                  jdata = {}  
               results[f"frame_{frame_index}"] = jdata     
      return results
   
   def write_results(self, results, filename):
      with open(filename, 'w', encoding='utf-8') as f:
         json.dump(results, f, ensure_ascii=False, indent=4)   

   def collect_and_write_results(self, filename):
      results = self.collect_results()
      self.write_results(results, filename)
      print(f"Collected results written to {filename}")

def main():
   nlf = NLF()
   try:
      nlf.load_config('nlf_config.json')
   except Exception as e:
      print(f"Error loading config: {e}")
      nlf.writesample_config('sample_nlf_config.json')
      print("Sample configuration file 'sample_nlf_config.json' has been created. Please edit it with your settings and rename it to 'nlf_config.json'.")
      return
   #nlf.model_path = 'models/nlf_l_multi.torchscript'
   print('Load Model')
   nlf.load_model()
   nlf.process_video()
if __name__ == "__main__":
   main()   
