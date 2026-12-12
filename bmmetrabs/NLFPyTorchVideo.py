#!/usr/bin/env python3
print('Loading libraries')
import os
import numpy as np
import cv2
import json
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


class NLF:
   def __init__(self):
      self.model = None 
      self.marker_names = np.load(f'{home_data}/canonical_verts/MarkerNames{num_verts}.npy')
      self.cano_verts = np.load(f'{home_data}/canonical_verts/Markers{num_verts}.npy')
      self.cano_joints = np.load(f'{home_data}/canonical_joints/smpl.npy')
      self.cano_all = np.concatenate([self.cano_verts, self.cano_joints], axis=0 )
      self.video = None
      self.video_length = -1
      self.model_path = None
      self.raw_image = None
      self.num_verts = num_verts
      self.fov = 55.0  # Field of view in degrees
      self.maxdetections = 1  # Maximum number of detections to consider
      self.min_confidence = 0.5  # Minimum confidence threshold for detections NOT used in this code but can be used for filtering detections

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
         pred = self.model.detect_poses(image, weights,default_fov_degrees=self.fov, max_detections=self.maxdetections )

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
    print('<-out',name)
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
            T1,T2 = torch.split(pred['poses3d'][n], [self.num_verts,24],dim=-2)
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
      

b_do_image = False
def main():
   nlf = NLF()
   nlf.model_path = 'models/nlf_l_multi.torchscript'
   print('Load Model')
   nlf.load_model()
   if(b_do_image):
      print('Load Image')
      cvImg = nlf.load_image('input/default/Image0001.png')
   else:
      print('Load Video')
      nlf.open_video('input/default/BCjerk.mp4')
      print("Number of frames: ", nlf.video_length)
      cvImg = nlf.read_video_frame(1000)
      nlf.close_video()
   if cvImg is None:
      print("Error: Could not read image or video frame.")
      return
   print('Transform Image')
   image = nlf.transform_image(cvImg)
   print('Run Inference')
   pred = nlf.run_inference(image)
   nlf.print_results(pred)
   nlf.print_boxes(pred)
   nlf.DumpNLFjson(pred,1000,'nlf_{}.json')
if __name__ == "__main__":
   main()   
