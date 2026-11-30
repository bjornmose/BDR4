import bpy
import json
import os
import inspect
import sys
import time
import numpy as np


dir = os.path.dirname(bpy.data.filepath)
if not dir in sys.path:
    sys.path.append(dir )
    print(sys.path)

import BVT

# this next part forces a reload in case you edit the source after you first start the blender session
import importlib
importlib.reload(BVT)

from BVT import *



from bpy_extras.io_utils import ImportHelper
from bpy.props import StringProperty, BoolProperty, EnumProperty
from bpy.types import Operator

nOP_Box_X = 'SB_x'
nOP_Box_Y = 'SB_y'
nOB_ActionTimeScale = 'ActionTimeScale'
nOB_FilterInc = 'FilterInc'


joints_coco_19 =  [
        "neck",
        "nose",
        "pelv",
        "lsho",
        "lelb",
        "lwri",
        "lhip",
        "lkne",
        "lank",
        "rsho",
        "relb",
        "rwri",
        "rhip",
        "rkne",
        "rank",
        "leye",
        "lear",
        "reye",
        "rear"
    ]
    
    
joints_mpi_inf_3dhp_28 = [
#bones =  [
        "thor",
        "spi4",
        "spi2",
        "spin",
        "pelv",
        "neck",
        "head",
        "htop",
        "lcla",
        "lsho",
        "lelb",
        "lwri",
        "lhan",
        "rcla",
        "rsho",
        "relb",
        "rwri",
        "rhan",
        "lhip",
        "lkne",
        "lank",
        "lfoo",
        "ltoe",
        "rhip",
        "rkne",
        "rank",
        "rfoo",
        "rtoe"
    ]
      
#   "skeleton": "smpl+head_30",
joints_smpl_head_30 =[
        "pelv_smpl",
        "lhip_smpl",
        "rhip_smpl",
        "bell_smpl",
        "lkne_smpl",
        "rkne_smpl",
        "spin_smpl",
        "lank_smpl",
        "rank_smpl",
        "thor_smpl",
        "ltoe_smpl",
        "rtoe_smpl",
        "neck_smpl",
        "lcla_smpl",
        "rcla_smpl",
        "head_smpl",
        "lsho_smpl",
        "rsho_smpl",
        "lelb_smpl",
        "relb_smpl",
        "lwri_smpl",
        "rwri_smpl",
        "lhan_smpl",
        "rhan_smpl",
        "htop_mpi_inf_3dhp",
        "lear_coco",
        "leye_coco",
        "nose_coco",
        "rear_coco",
        "reye_coco"
    ]
    
# "skeleton": "smpl+head_30OM",
joints_smpl_head_30OM =[
        "pelv_smpl",
        "lhip_smpl",
        "rhip_smpl",
        "bell_smpl",
        "lkne_smpl",
        "rkne_smpl",
        "spin_smpl",
        "lank_smpl",
        "rank_smpl",
        "thor_smpl",
        "ltoe_smpl",
        "rtoe_smpl",
        "neck_smpl",
        "lcla_smpl",
        "rcla_smpl",
        "head_smpl",
        "lsho_smpl",
        "rsho_smpl",
        "lelb_smpl",
        "relb_smpl",
        "lwri_smpl",
        "rwri_smpl",
        "lhan_smpl",
        "rhan_smpl",
        "htop_mpi_inf_3dhp",
        "learcoco",
        "leyecoco",
        "nosecoco",
        "rearcoco",
        "reyecoco"
    ]
    
    
    
    
joints_all= [
        "lhip",
        "rhip",
        "bell",
        "lkne",
        "rkne",
        "spin",
        "lank",
        "rank",
        "thor",
        "ltoe",
        "rtoe",
        "neck",
        "lcla",
        "rcla",
        "head",
        "lsho",
        "rsho",
        "lelb",
        "relb",
        "lwri",
        "rwri",
        "lhan",
        "rhan",
        "pelv",
        "head_h36m",
        "head_muco",
        "head_sailvos",
        "htop_h36m",
        "htop_muco",
        "htop_sailvos",
        "lank_cmu_panoptic",
        "lank_h36m",
        "lank_muco",
        "lank_sailvos",
        "lcla_muco",
        "lear_cmu_panoptic",
        "lear_sailvos",
        "lelb_cmu_panoptic",
        "lelb_h36m",
        "lelb_muco",
        "lelb_sailvos",
        "leye_cmu_panoptic",
        "leye_sailvos",
        "lfin_h36m",
        "lfoo_h36m",
        "lfoo_muco",
        "lhan_muco",
        "lhan_sailvos",
        "lhip_cmu_panoptic",
        "lhip_h36m",
        "lhip_muco",
        "lhip_sailvos",
        "lkne_cmu_panoptic",
        "lkne_h36m",
        "lkne_muco",
        "lkne_sailvos",
        "lsho_cmu_panoptic",
        "lsho_h36m",
        "lsho_muco",
        "lsho_sailvos",
        "lthu_h36m",
        "ltoe_h36m",
        "ltoe_muco",
        "ltoe_sailvos",
        "lwri_cmu_panoptic",
        "lwri_h36m",
        "lwri_muco",
        "lwri_sailvos",
        "neck_cmu_panoptic",
        "neck_h36m",
        "neck_muco",
        "neck_sailvos",
        "nose_cmu_panoptic",
        "nose_sailvos",
        "pelv_cmu_panoptic",
        "pelv_h36m",
        "pelv_muco",
        "pelv_sailvos",
        "rank_cmu_panoptic",
        "rank_h36m",
        "rank_muco",
        "rank_sailvos",
        "rcla_muco",
        "rear_cmu_panoptic",
        "rear_sailvos",
        "relb_cmu_panoptic",
        "relb_h36m",
        "relb_muco",
        "relb_sailvos",
        "reye_cmu_panoptic",
        "reye_sailvos",
        "rfin_h36m",
        "rfoo_h36m",
        "rfoo_muco",
        "rhan_muco",
        "rhan_sailvos",
        "rhip_cmu_panoptic",
        "rhip_h36m",
        "rhip_muco",
        "rhip_sailvos",
        "rkne_cmu_panoptic",
        "rkne_h36m",
        "rkne_muco",
        "rkne_sailvos",
        "rsho_cmu_panoptic",
        "rsho_h36m",
        "rsho_muco",
        "rsho_sailvos",
        "rthu_h36m",
        "rtoe_h36m",
        "rtoe_muco",
        "rtoe_sailvos",
        "rwri_cmu_panoptic",
        "rwri_h36m",
        "rwri_muco",
        "rwri_sailvos",
        "spi2_muco",
        "spi4_muco",
        "spin_h36m",
        "spin_muco",
        "spin_sailvos",
        "thor_muco"
    ]

joints_picked= [
        "lkne",
        "rkne",
        "spin",
        "lank",
        "rank",
        "thor",
        "ltoe",
        "rtoe",
        "neck",
        "lcla",
        "rcla",
        "head",
        "lsho",
        "rsho",
        "lelb",
        "relb",
        "lwri",
        "rwri",
        "lhan",
        "rhan",
        "pelv",
        "htop_muco",
        "lear_cmu_panoptic",
        "leye_cmu_panoptic",
        "leye_sailvos",
        "lhip_h36m",
        "nose_cmu_panoptic",
        "pelv_h36m",
        "rear_cmu_panoptic",
        "reye_cmu_panoptic",
        "reye_sailvos",
        "rhip_h36m",
    ]



skel_list ={
    "smpl+head_30OM":joints_smpl_head_30OM,
    "smpl+head_30":joints_smpl_head_30,
    "mpi_inf_3dhp_28":joints_mpi_inf_3dhp_28,
    "coco_19":joints_coco_19,
    "":joints_picked,
    "all":joints_all
    }
#string constants
cs_inputCollection = "NLF_Input"
cs_vertices_3d     = "vertices3d"
cs_markers         = "markers"
cs_vertices_3dv    = "vertices3d_{}"




def cocoloc(bone,cname,IDtarget,pxname):
    crc = bone.constraints.get('L_'+pxname+cname)
    if crc is None:
        target = bpy.data.objects.get(IDtarget)
        if target is None:
            print('MISSING TARGET:',IDtarget)
            return('FAILED')
        crc = bone.constraints.new('COPY_LOCATION')
        crc.target = target
        crc.name = 'L_'+pxname+cname
    else:
        target = bpy.data.objects.get(IDtarget)
        if target is None:
            print('MISSING TARGET:',IDtarget)
            bone.constraints.remove(crc)
            return('FAILED')
        crc.target = target
        print(bone.name,IDtarget, 'loc_update')
        return('FINISHED')

	

def readArmatureRestPos(name,jPre,deko,scalediv):
    d_min = 100000.0
    res_arm = None
    pname = cs_vertices_3d
    boxes = None
    try: 
        with open(name) as json_file:
            data = json.load(json_file)
    except:
        print('except',name)
        return res_arm
    #override if version is avail    
    try:
        v = data['version']
        if (v>1):
           pname = cs_vertices_3dv.format(0) 
    except:
        pass
         
    try:
        gotpose = data[pname]
    except:
        print('no pose')
        return res_arm
    
    p1 = data[pname]
    if (not p1): return res_arm
    aPre = 'Arm_'
    res_arm = create_armature(aPre+jPre+deko,'TestBone')
    if hasattr(res_arm.data,'collections'): 
        col = res_arm.data.collections.get(cs_inputCollection)
        if col is None:
            col = res_arm.data.collections.new(cs_inputCollection)

    bpy.ops.object.mode_set(mode='OBJECT')
    try: #B2.7 style
        bpy.context.scene.objects.active = res_arm
        res_arm.select=True
        bpy.ops.object.mode_set(mode='EDIT')
        bones = bpy.context.active_object.data.edit_bones
    except:
        try: #B3xx style
          print('B3.xx style')
          bpy.context.view_layer.objects.active = res_arm
          res_arm.select_set(True)
          bpy.ops.object.mode_set(mode='EDIT')
          bones = bpy.context.active_object.data.edit_bones
        except Exception as error:
            print('ERROR',error)
            return res_arm

   


    
    for joint in p1:
        jName = joint[0]
        bone = bones.new(jName)
        lx = joint[1] / scalediv
        ly = joint[2] / scalediv
        lz = joint[3] / scalediv
        bone.head = (lx,ly,lz)
        bone.tail = (lx,ly,lz+1.0)
        try: #fails in B4.2
            bone.layers=(True, False , False, False, False, False, False, False, False, False, False, False, False, False, False, False,
             False, False, False, False, False, False, False, False, False, False, False, False, False, False, False, False)
        except:
            col.assign(bone)
            pass
            


    #create template for coustom display
    cs_rew_looks_like = 'E_raw_Looks_like'
    raw_Looks_like = bpy.data.objects.get(cs_rew_looks_like)
    if (raw_Looks_like is None):
        raw_Looks_like = createEmpty(cs_rew_looks_like,0.1,'SPHERE')
            
    bpy.ops.object.mode_set(mode='OBJECT')
    if (True):
        for joint in p1:
            jname = joint[0]
            bone = res_arm.pose.bones.get(jname)
            if bone is not None:
                cname = '_'+jname
                IDtarget = jPre+'_'+jname
                cocoloc(bone,cname,IDtarget,jPre)
                bone.custom_shape = raw_Looks_like
        res_arm["bakestep"]=1
    return res_arm


def makejoints(parent,joints,pre):
    for joint in joints:
        objname = pre + joint
        obj = bpy.data.objects.get(objname)
        if ( not obj):
            obj = createEmpty(objname,0.1,'SPHERE')
            obj.parent = parent
    
def readNLFJoints(name,pat):
    res =[]
    print('Filter:',pat)
    try: 
        with open(name) as json_file:
            data = json.load(json_file)
            joints = data[cs_markers]
            for jo in joints:
                #print('Filter',pat,jo)
                if pat in jo:
              	   res.append(jo)  
    except:
        print('except',name)
        return (None)
    return(res)




def readnlf(name,frame,box,jPre,sf):
    d_min = 100000.0
    res_box = box
    _pname = cs_vertices_3d
    boxes = None
    try: 
        with open(name) as json_file:
            data = json.load(json_file)
    except:
        print('except',name)
        return res_box
    '''
    try:
        failmsg = data['fail']
        return res_box
    except:
        pass
        #print('no fail')
    '''
    #version override
    try:
        v = data['version']
        if (v>1):
           _pname = cs_vertices_3dv.format(0) 
    except:
        pass

    try:
        gotpose = data[_pname]
    except:
        print('no pose')
        return res_box
    try:
        boxes = data['boxes']
    except:
        print('no boxes')
    if (boxes):
        print('DO BOXES')                
        l =len(boxes)
        if l>0:
          xb = boxes[0][0]
          yb = boxes[0][1]
          res_box = [xb,yb]
          d_min = (xb - box[0])*(xb - box[0]) +(yb - box[1])*(yb - box[1]) 
        for nb in range(1,l):
            xn = boxes[nb][0]
            yn = boxes[nb][1]
            dn = (xn - box[0])*(xn - box[0]) +(yn - box[1])*(yn - box[1])
            print('dn',dn,'d_min',d_min)
            if dn < d_min:
                res_box = [xn,yn]
                d_min = dn
                _pname=cs_vertices_3dv.format(nb)
                print(res_box,_pname)        
    
    p1 = data[_pname]
    if (not p1): return res_box
    missmatch = 0
    for joint in p1:
        jName = jPre + joint[0]
        #print(jName)
        obj = bpy.data.objects.get(jName)
        if (obj):
            lx = joint[1] / sf
            ly = joint[2] / sf
            lz = joint[3] / sf
            fcu_x = obj.animation_data.action.fcurves[0]
            fcu_y = obj.animation_data.action.fcurves[1]
            fcu_z = obj.animation_data.action.fcurves[2]
            fcu_x.keyframe_points.insert(frame,lx,options={'NEEDED','FAST'})
            fcu_y.keyframe_points.insert(frame,ly,options={'NEEDED','FAST'})
            fcu_z.keyframe_points.insert(frame,lz,options={'NEEDED','FAST'})
        else:
            missmatch += 1
            #print('joint missmatch',jName)
    #print('Joints UnUsed:',100*missmatch/len(p1),'%')
    return res_box


''' 
kind of man in the middle aproach
collect a 3D track: (time[frame] location(x.y,z)) for each NLF joint
the place to apply fiters
'''
class C_rawNLFData():
    def __init__(self) -> None:
        self.myData = {}
        self.myBoxes = {}
        self.firstframe = 1000
        self.lastframe = -1000
        self.channels = {}
        self.joints = []
        self.box = [0.0,0.0]
        self.boxindex=999
        self.dir_Y = 1.
        self.window_size = 20
        self.outpath=''
        pass

    def choose_box(self,pname,boxes):
        rname = pname
        l =len(boxes)
        if l>1:
          xb = boxes[0][0]
          yb = boxes[0][1]
          d_min = (xb - self.box[0])*(xb - self.box[0]) +(yb - self.box[1])*(yb - self.box[1]) 
          for nb in range(1,l):
            xn = boxes[nb][0]
            yn = boxes[nb][1]
            dn = (xn - self.box[0])*(xn - self.box[0]) +(yn - self.box[1])*(yn - self.box[1])
            #print('dn',dn,'d_min',d_min)
            if dn < d_min:
                self.box = [xn,yn]
                d_min = dn
                rname=cs_vertices_3dv.format(nb)
                if (self.boxindex != nb):
                  print('Box Switch',pname)        
                  self.boxindex = nb
        return (rname) 
        

    def addframe(self,name,frame):
        pname = cs_vertices_3d
        v = 0
        try: 
            with open(name) as json_file:
                data = json.load(json_file)
                #override if version is avail
                try:
                  v = data['version']
                  #print('v',2)
                  if (v>1):
                    pname = cs_vertices_3dv.format(0)
                    #print(pname)
                except:
                  pass
                boxes = data['boxes'] # at least on box must be there
                if (v>1): #earlier versions may have more boxes but no data
                  pname = self.choose_box(pname,boxes)
                self.myData[frame] = data[pname]
                self.joints = data[cs_markers]
                self.myBoxes[frame] = boxes
                if self.firstframe > frame : self.firstframe = frame
                if self.lastframe < frame : self.lastframe = frame
        except:
            print('Failed to read/process',name)
        return
    
    def extract_all(self):
        for ch in self.joints:
            print('Extracting',ch)
            chdata = self.extract_channel(ch)
            self.channels[ch] = chdata

        sb = self.filter_boxes()
        with open(self.outpath+'smoothbox.json', 'w') as f:
            json.dump(sb, f, indent=4)
            f.close()

        with open(self.outpath+'rawbox.json', 'w') as f:
            json.dump(self.myBoxes, f, indent=4)
            f.close()


            #print('\n****xx***',sb) 
            #print('\n****xx***',ch,chdata,) // ok that works

    def extract_channel(self,chname):
        channel = {}
        for frame in range (self.firstframe,self.lastframe+1):
            try:
              f = self.myData[frame]
              for joint in f:
                chn = joint[0]
                if chn == chname:
                  x = joint[1]
                  y = joint[2]
                  z = joint[3]
              channel[frame] = (x,y,z)
            except: 
                pass
            channel[frame] = (x,y,z)
        return channel


    def filter_boxes(self):
        # raw_boxes is dict frame -> list of boxes
        # Apply temporal median filter to each channel of each box
        smoothed = {}
        if not self.myBoxes:
            return smoothed
        frames = sorted(self.myBoxes.keys())
        if not frames:
            return smoothed
        num_boxes = len(self.myBoxes[frames[0]])
        for box_idx in range(num_boxes):
            time_series = []
            valid_frames = []
            for frame in frames:
                if box_idx < len(self.myBoxes[frame]):
                    box = self.myBoxes[frame][box_idx]
                    if len(box) >= 4:  # Assume [x, y, w, h]
                        time_series.append(box)
                        valid_frames.append(frame)
            # Apply median filter for each channel
            smoothed_series = []
            for i in range(len(time_series)):
                start = max(0, i - self.window_size // 2)
                end = min(len(time_series), i + self.window_size // 2 + 1)
                window = time_series[start:end]
                if window:
                    median_box = [
                        np.median([b[0] for b in window]),
                        np.median([b[1] for b in window]),
                        np.median([b[2] for b in window]),
                        np.median([b[3] for b in window])
                    ]
                    smoothed_series.append(median_box)
                else:
                    smoothed_series.append(time_series[i])  # Fallback
            # Assign smoothed boxes back to frames
            for i, frame in enumerate(valid_frames):
                if frame not in smoothed:
                    smoothed[frame] = []
                smoothed[frame].append(smoothed_series[i])
        self.smoothboxes = smoothed
        return smoothed

    
    def inject_action(self,obj,chdata,sf,tf):
        fcu_x = obj.animation_data.action.fcurves[0]
        fcu_y = obj.animation_data.action.fcurves[1]
        fcu_z = obj.animation_data.action.fcurves[2]
        for frame in range (self.firstframe,self.lastframe+1):
          try:  
            loc = chdata[frame] 
            lx = loc[0]/ sf
            ly = loc[1]/ sf *  self.dir_Y
            lz = loc[2]/ sf
            frs = frame * tf/100.0
            fcu_x.keyframe_points.insert(frs,lx,options={'NEEDED','FAST'})
            fcu_y.keyframe_points.insert(frs,ly,options={'NEEDED','FAST'})
            fcu_z.keyframe_points.insert(frs,lz,options={'NEEDED','FAST'})
          except (KeyError):
            pass  
        
    def redavg(self,chdata,w):
        res = {}
        lx = ly = lz = 0.
        n = 0
        for frame in range (self.firstframe,self.lastframe+1):
          try:  
            loc = chdata[frame] 
            lx += loc[0]
            ly += loc[1]
            lz += loc[2]            
            n  += 1
          except (KeyError):
            pass 
          if ( (n > 0) and  (frame % w ) == 0):
              res[frame] = (lx/n,ly/n,lz/n)
              n = 0
              lx = ly = lz = 0.
        return res

    def redmedian(self,chdata,incr,w):
        res = {}
        for step in range (self.firstframe,self.lastframe+1,incr):
          lx = []
          ly = []
          lz = []
          for frame in range(1,w+1):
              try:  
                loc = chdata[step+frame - w//2] 
                lx.append(loc[0])
                ly.append(loc[1])
                lz.append(loc[2])            
              except (KeyError):
                pass 
        
          l = len(lx)
          if l > 0:
              mx=np.median(lx)
              my=np.median(ly)
              mz=np.median(lz)
              res[step] = (mx,my,mz)
        return res

    def redfilter(self,chdata,filter,w):
        res = {}
        fl = len (filter)
        for step in range (self.firstframe,self.lastframe+1,w):
          lx = 0.
          ly = 0.
          lz = 0.
          k = 0
          for n in range(0,fl):
              try:  
                loc = chdata[step+n - fl//2] 
                lx += filter[n] * loc[0]
                ly += filter[n] * loc[1]
                lz += filter[n] * loc[2]     
                k  += filter[n]
              except (KeyError):
                pass 
          res[step] = (lx/k,ly/k,lz/k)
        
        return res
        
        
    
    def _dump(self):
        print(self.myData)
        return



def readnlf2D(name,frame,box,jPre,rx,ry,sf):
    d_min = 100000.0
    res_box = box
    pname = 'pose2d' 
    boxes = None
    try: 
        with open(name) as json_file:
            data = json.load(json_file)
    except:
        print('except',name)
        return res_box
    '''
    try:
        failmsg = data['fail']
        return res_box
    except:
        pass
        #print('no fail')
    '''
    try:
        gotpose = data[pname]
    except:
        print('no pose')
        return res_box
    try:
        boxes = data['boxes']
    except:
        print('no boxes')
    if (boxes):
        print('DO BOXES')                
        l =len(boxes)
        if l>0:
          xb = boxes[0][0]
          yb = boxes[0][1]
          res_box = [xb,yb]
          d_min = (xb - box[0])*(xb - box[0]) +(yb - box[1])*(yb - box[1]) 
        for nb in range(1,l):
            xn = boxes[nb][0]
            yn = boxes[nb][1]
            dn = (xn - box[0])*(xn - box[0]) +(yn - box[1])*(yn - box[1])
            print('dn',dn,'d_min',d_min)
            if dn < d_min:
                res_box = [xn,yn]
                d_min = dn
                pname='pose2d{0:d}'.format(nb+1)
                print(pname)        
    
    p1 = data[pname]
    if (not p1): return res_box
    missmatch = 0
    _rx=bpy.data.scenes[0].render.resolution_x
    _ry=bpy.data.scenes[0].render.resolution_y
    for joint in p1:
        jName = jPre + joint[0]
        #print(jName)
        obj = bpy.data.objects.get(jName)
        if (obj):
            lx = (joint[1]-rx/2) / sf 
            lz = (-joint[2]+ry/2) / sf
            #lz = joint[3] / sf
            ly = 0
            fcu_x = obj.animation_data.action.fcurves[0]
            fcu_y = obj.animation_data.action.fcurves[1]
            fcu_z = obj.animation_data.action.fcurves[2]
            fcu_x.keyframe_points.insert(frame,lx,options={'NEEDED','FAST'})
            fcu_y.keyframe_points.insert(frame,ly,options={'NEEDED','FAST'})
            fcu_z.keyframe_points.insert(frame,lz,options={'NEEDED','FAST'})
        else:
            missmatch += 1
            #print('joint missmatch',jName)
    print('Joints UnUsed:',100*missmatch/len(p1),'%')
    return res_box        

#More advanced animation, editing animation curves, building an spiral.
def makeactions_2d():
    for bone in bones:
        obj = bpy.data.objects.get(bone)
        print(obj)
        if (obj) :
            obj.animation_data_create()
            obj.animation_data.action = bpy.data.actions.new(name=bone+'Action')
            fcu_x = obj.animation_data.action.fcurves.new(data_path="location", index=0)
            fcu_y = obj.animation_data.action.fcurves.new(data_path="location", index=1)
            #fcu_z = obj.animation_data.action.fcurves.new(data_path="location", index=2)

def makeactions_3d(joints,pre):
    n_reused = 0
    n_created = 0
    for joint in joints:
        obj = bpy.data.objects.get(pre+joint)
        if (obj) :
            if obj.animation_data is None:
                obj.animation_data_create()
            if obj.animation_data.action is None: 
                n_created += 1
                obj.animation_data.action = bpy.data.actions.new(name=pre+joint+'3D')
                fcu_x = obj.animation_data.action.fcurves.new(data_path="location", index=0)
                fcu_y = obj.animation_data.action.fcurves.new(data_path="location", index=1)
                fcu_z = obj.animation_data.action.fcurves.new(data_path="location", index=2)
            else:
                #print('continue / replace ',obj.animation_data.action.name )
                n_reused += 1
    print('makeactions_3d continue',n_reused,'of',len(joints))
    return [n_reused,n_created,len(joints)]
                
def completeObjectProperties(obj):
    try:
        T=obj["infile"]
    except: 
        obj["infile"] = '/NLFdata'

    try:
        T=obj["inpath"]
    except: 
        obj["inpath"] = '*none*'

    try:
        T=obj["start_frame"]
    except: 
        obj["start_frame"] = 1

    try:
        T=obj["end_frame"]
    except: 
        obj["end_frame"]   = 5

    try:
        T=obj[nOB_FilterInc] 
    except:
        obj[nOB_FilterInc]   = 1
    try:
        T=obj["scaledidvisor"] 
    except:
        obj["scaledidvisor"]   = 100.
    try:
        T=obj["ZBA"] 
    except:
        obj["ZBA"]   = 1
    obj["nlf"] = 1  
    try:
        tof=obj["tof"] 
    except:
        obj["tof"]=3
        tof=3
    try:
        frw=obj["frw"] 
    except:
        frw=100
        obj["frw"]=frw
    try:
        r = obj[nOP_Box_X] 
        r = obj[nOP_Box_Y]
        r = obj[nOB_ActionTimeScale] 
    except:
        obj[nOP_Box_X] = 0.0
        obj[nOP_Box_Y] = 0.0
        obj[nOB_ActionTimeScale] = 100.0
    try:
        domirr=obj["domirr"] 
    except:
        obj["domirr"]=0
    

        
      
                
                
class read_nlf_info(bpy.types.Operator):
    """read info file"""
    bl_idname = "object.read_nlf_info"
    bl_label = "read_nlf_job"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        try:
            p=obj["inpath"]
            p += "jobinfo.json"
            #print(p)
            if p != None:
                if os.path.exists(p):
                    i=1
                else: i =0
        except:
                i = 0
        
        return i>0


    def execute(self, context):
        obj = context.active_object
        name = obj['inpath']+"jobinfo.json"
        print('******read jobinfo.json *******')
        print(name)
        with open(name) as json_file:
            data = json.load(json_file)
            print(data)
            res = data['skeleton']
            obj['skeleton'] = res
            res = data['start']
            obj['start_frame'] = res
            res = data['end']
            obj['end_frame'] = res

        return {'FINISHED'}

'''
pretty much pointless that way removed from UI 
'''
class push_down_joints_action(bpy.types.Operator):
    bl_idname = "object.push_down_joints_action"
    bl_label = "push_down_joints_action"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        return i>0
    
    def execute (self,context):
        obj = context.active_object
        pre = obj.name + '_'
        try:
            res = obj['skeleton']
            joints = skel_list[res]
        except:
            print('missing joint list')
            return {'CANCELLED'}
            
        for joint in joints:
            obj = bpy.data.objects.get(pre+joint)
            if (obj) :
                if obj.animation_data is not None:
                    action = obj.animation_data.action
                    if action is not None:
                        #print('push down Action', obj.name)
                        track = obj.animation_data.nla_tracks.new()
                        stript = track.strips.new(action.name, action.frame_range[0], action)
                        obj.animation_data.action = None
              
        
        return {'FINISHED'}        
    

class delete_childen_actions(bpy.types.Operator):
    bl_idname = "object.delete_children_actions"
    bl_label = "delete_children_actions"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        return i>0
    
    def execute (self,context):
        obj = context.active_object
        for ch in obj.children:
          if ch.animation_data is not None:
            ch.animation_data.action = None
        return {'FINISHED'}        

class delete_childen(bpy.types.Operator):
    bl_idname = "mtr.delete_children"
    bl_label = "delete_children"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        return i>0
    
    def execute (self,context):
        obj = context.active_object
        for ch in obj.children:
          deleteObject(ch.name)
        return {'FINISHED'}        


class _ETA():
    def __init__(self,items):
      try:
        self.starttick =time.monotonic_ns()
      except:
        self.starttick =time.monotonic()*1000000000.      
      self.curtick = self.starttick 
      self.prevtick = self.curtick  
      self.items =items
      self.itemsdone =0
      self.tpifs=0.
      self.tpifloating=0.
      self.slopefs=0.
      self.slopefloating=0.
      self.timelefs=0.
      self.timeelapsed=0
      self.timeleftfloating=0.
      
    
    #@classmethod
    def ticknow(self,itdone,plen):
     prevtpifs = self.tpifs
     prevtpifloating = self.tpifloating
     self.prevtick = self.curtick
     self.itemsdone = itdone 
     try:
       ticknow = time.monotonic_ns()
     except:
       ticknow = time.monotonic()*1000000000.
     self.curtick = ticknow 
     self.timeelapsed = (ticknow - self.starttick)
     self.tpifs = self.timeelapsed / itdone
     #we need to have previos values
     if (itdone > 1):
       self.tpifloating=((self.curtick-self.prevtick)+plen*self.tpifloating) /(plen+1)
       self.slopefs = ((self.tpifs - prevtpifs) + plen*self.slopefs) /(plen+1)
       self.slopefloating= ((self.tpifloating-prevtpifloating) + plen*self.slopefloating) /(plen+1)
       self.timeleftfloating = self.tpifloating * (self.items - self.itemsdone)
       self.timelefs = self.tpifs * (self.items - self.itemsdone)
     
     
    def gettpifs(self):
      return(self.tpifs/1000000)

    def gettotal(self):
      total = (self.curtick - self.starttick)
      return(total/1000000000)

    def timeleftfloating_sec(self):
      tl = self.timeleftfloating/1000000000
      return(tl) 
      
    def guesttotal(self):
      tt = (self.timeelapsed + self.timeleftfloating)/1000000000 
      return(tt)

    def guesttotalslopefs(self):
      tpi = self.tpifs + self.slopefs * (self.items - self.itemsdone)
      tt = (self.timeelapsed + tpi * (self.items - self.itemsdone))/1000000000
      return(tt)

    def guesttotalslopefloating(self):
      tpi = self.tpifloating+ self.slopefloating * (self.items - self.itemsdone)
      tt = (self.timeelapsed + tpi * (self.items - self.itemsdone))/1000000000
      return(tt)

    def guestleft(self):
      tpi = self.tpifs + self.slopefs * (self.items - self.itemsdone)
      tl = (tpi * (self.items - self.itemsdone))/1000000000
      return(tl) 

    def guestleftfloating(self):
      tpi = self.tpifloating+ self.slopefloating * (self.items - self.itemsdone)
      tl = (tpi * (self.items - self.itemsdone))/1000000000
      return(tl) 


    
def progbar(pv,blen):
  bar = ''
  for i in range(0,blen):    
    if (i < pv*blen/100):
      bar = bar+'X'
    else:
      bar = bar+'_'
  return bar
  

class import_nlf(bpy.types.Operator):
    bl_idname = "object.import_nlf_operator"
    bl_label = "Import nlf data"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        try:
            p=obj["inpath"]
            #print(p)
            if p != None:
                if os.path.exists(p):
                    i=1
                else: i =0
        except: 
            i = 0

        return i>0
    
    def execute (self,context):
        obj = context.active_object
        print('importNLFJson----------------Start' ) 
        '''
        try:
            res = obj['skeleton']
            joints = skel_list[res]
            print('Object defined joints')
        except:
            print('## Manual joints ## in ',__file__,'line:',inspect.currentframe().f_lineno)
            joints = joints_coco_19
#           joints = joints_smpl_head_30 
#            joints = joints_mpi_inf_3dhp_28
        '''
        completeObjectProperties(obj)
        sf = obj["scaledidvisor"]
        tof=obj["tof"] 
        frw=obj["frw"] 
        zba=obj["ZBA"]
        domirr=obj["domirr"]

        pre = obj.name + '_'
        file = obj['inpath']+obj["infile"] 
        start_frame = obj["start_frame"]
        incr = obj[nOB_FilterInc]
        end_frame = obj["end_frame"] + incr
        print(file,start_frame,end_frame,incr)
        # read the joints from data 
        Name='{0:}{1:04d}.json'.format(file,start_frame)
        #When we have all here set a filter with label _XXXX to pick up only one skeleton/joint model 
        pat= ''
        #pat= '_smpl'
        #pat= '_coco'
        #pat= '__h36m'
        #pat= '_gpa'
        #pat= '_aspset'
        #pat= '_smplx'
        #pat= '_3doh'
        #pat= '_3dpeople'
        #pat= '_bmlmovi'
        #pat= '_mads'
        #pat= '_umpm'
        #pat= '_bmhad'
        #pat= '_totcap'
        #pat= '_jta'
        #pat= '_ikea'
        #pat= '_human4d'
        #pat= '_ghum'
        #pat= '_kinectv2'
        #pat= ''
        
        joints = readNLFJoints(Name,pat)
        print('joints from data')
        print(joints)

        makejoints(obj,joints,pre) 
        makeactions_3d_res = makeactions_3d(joints,pre)
            
          
        TheFilterCass = C_rawNLFData()
        TheFilterCass.outpath =  obj['inpath']
        sbx = obj[nOP_Box_X]
        sby = obj[nOP_Box_Y]
        TheFilterCass.box=[sbx,sby]
        tf = obj[nOB_ActionTimeScale]
        if  domirr :
            TheFilterCass.dir_Y = -1.
        else:
            TheFilterCass.dir_Y = 1.

        #read all frames from source
        for i in range (start_frame ,end_frame):
            Name='{0:}{1:04d}.json'.format(file,i)
            if zba > 0:
              TheFilterCass.addframe(Name,i-start_frame)
              #box=readnlf(Name,i - start_frame,box,pre,sf)
            else:
              TheFilterCass.addframe(Name,i)
              #box=readnlf(Name,i,box,pre,sf)
            progress =  (i-start_frame) * 100/(end_frame-start_frame)
            txt = "{0:06d}:{1:06d} {2:}".format(i,end_frame,progbar(progress,30)) 
            print(txt, end="\r") 

        print('First',TheFilterCass.firstframe,'Last',TheFilterCass.lastframe)
        TheFilterCass.extract_all()
        fw = int (incr * frw / 100)      
        for ch in TheFilterCass.joints:
            chstunt = ch
            if domirr :
               if chstunt[0] == 'r':
                  chstunt = chstunt.replace('r','l',1)
               elif chstunt[0] == 'l':
                  chstunt = chstunt.replace('l','r',1)

            jName = pre + chstunt
            obj = bpy.data.objects.get(jName)
            chdata = TheFilterCass.channels[ch]
            #apply filter here +++     
            #calculated filters
            avfilter = []
            for i in range (0 ,fw+1):
                avfilter.append(1.0)

            
            
            if (incr > 0):
                if tof == 0: 
                      print('->Raw->Action',ch)
                      res = chdata
                if tof == 1:
                      print('->AverageFilter->Action',ch)
                      res = TheFilterCass.redavg(chdata,incr)
                elif tof == 2:
                      print("->MedianFilter(w={0:03d})->Action {1:} ".format(fw,ch) )
                      #print(txt)
                      res = TheFilterCass.redmedian(chdata,incr,fw)
                elif tof == 3:
                      print('->KernelFilter5->Action',ch)
                      filter = [1.0,2.0,6.0,2.0,1.0]
                      res = TheFilterCass.redfilter(chdata,filter,incr)
                elif tof == 4:
                      print("->AverageFilter(w={0:03d})->Action {1:} ".format(fw,ch) )
                      res = TheFilterCass.redfilter(chdata,avfilter,incr)
                elif tof == 5:
                      print('->KernelFilter9->Action',ch)
                      filter = [1.0,1.0,2.0,4.0,6.0,4.0,2.0,1.0,1.0]
                      res = TheFilterCass.redfilter(chdata,filter,incr)
                elif tof == 6:
                      print('->KernelFilter3->Action',ch)
                      filter = [1.0,4.0,1.0]
                      res = TheFilterCass.redfilter(chdata,filter,incr)
                elif tof == 7:
                      print('->Combined->Action',ch)
                      filter = [1.0,4.0,6.0,4.0,1.0]
                      res = TheFilterCass.redfilter(chdata,filter,incr)
                      filter = [1.0,2.0,-4.0,14.0,-4.0,2.0,1.0]
                      res = TheFilterCass.redfilter(res,filter,incr)
                #apply filter here ----
                TheFilterCass.inject_action(obj,res,sf,tf)
                     
                
            else:
                print('Do nothing',ch)
                


        if zba > 0:
            bpy.context.scene.frame_start = 0
            bpy.context.scene.frame_end = TheFilterCass.lastframe
            #bpy.context.scene.frame_end = int((end_frame-start_frame) * tf/100.0)
        else:
            bpy.context.scene.frame_start = start_frame
            bpy.context.scene.frame_end = end_frame


        print(txt)
        print('updated',makeactions_3d_res[0],'created',makeactions_3d_res[1],'of',makeactions_3d_res[2],'actions')
        print('importNLFJson----------------End' )
        return {'FINISHED'}        
    
    
    
class import_nlf2D(bpy.types.Operator):
    bl_idname = "object.import_nlf2d_operator"
    bl_label = "Import nlf 2d data"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        try:
            p=obj["inpath"]
            #print(p)
            if p != None:
                if os.path.exists(p):
                    i=1
                else: i =0
        except: 
            i = 0

        return i>0
    
    def execute (self,context):
        obj = context.active_object
        print('importNLFJson----------------Start' ) 
        try:
            res = obj['skeleton']
            joints = skel_list[res]
            print('Object defined joints')
        except:
            print('## Manual joints ## in ',__file__,'line:',inspect.currentframe().f_lineno)
            joints = joints_coco_19
#           joints = joints_smpl_head_30 
#            joints = joints_mpi_inf_3dhp_28
        print(joints)
        pre = obj.name + '_'
        makejoints(obj,joints,pre) 
        makeactions_3d_res = makeactions_3d(joints,pre)
        file = obj['inpath']+obj["infile"] 
        start_frame = obj["start_frame"]
        incr = obj[nOB_FilterInc]
        end_frame = obj["end_frame"] + incr
        print(file,start_frame,end_frame,incr)
        box = [0.0,0.0]
        try:
          sf = obj["scaledidvisor"]
        except:
          sf = 100
          obj["scaledidvisor"] = sf
        rx=bpy.data.scenes[0].render.resolution_x
        ry=bpy.data.scenes[0].render.resolution_y
        for i in range (start_frame ,end_frame,incr):
            Name='{0:}{1:04d}.json'.format(file,i)
            bpy.context.scene.frame_set(i)
            print(Name)
            box=readnlf2D(Name,i,box,pre,rx,ry,sf) 
            print(box)
        print('updated',makeactions_3d_res[0],'created',makeactions_3d_res[1],'of',makeactions_3d_res[2],'actions')
        print('importNLFJson----------------End' )
        return {'FINISHED'}        

    

class make_nlf(bpy.types.Operator):
    bl_idname = "object.make_nlf_operator"
    bl_label = "Make nlf root"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        return (i == 0)
    
    def execute (self,context):
        obj = context.active_object
        completeObjectProperties(obj)
        obj["nlf"] = 1  
        obj["~armature"] = '*none*'  

        
        #
        #clear = lambda: os.system('clear')
        #clear()
#        print('NLFJson----------------Start' )     
#        joints = joints_coco_19
#        joints = joints_smpl_head_30
#        joints = joints_mpi_inf_3dhp_28 
#        print(joints)
#        makejoints(obj,joints) 
#        makeactions_3d(joints);
#        print('NLFJson----------------End' )
        return {'FINISHED'}        

def set_importpath(context, filepath, use_some_setting):
    print("Data in ",filepath)
    obj = context.active_object
    completeObjectProperties(obj)
    obj["inpath"] = os.path.dirname(filepath)+'/'
    try:
        f = open(filepath, 'r', encoding='utf-8')
        data = f.read()
        print(data)
        f.close()
    except:
        print('Failed to open',filepath)
        
    try:
        with open(filepath) as json_file:
            data = json.load(json_file)
            res = data['skeleton']
            obj['skeleton'] = res
            try:
                j = skel_list[res]
                print('skeleton:',res,'OK')
            except:
                print('***skeleton ? ****')
            res = data['start']
            obj['start_frame'] = res
            res = data['end']
            obj['end_frame'] = res
            print('automacik DONE')
    except:
        print('automacik failed')
    return {'FINISHED'}


class findNLFData(Operator, ImportHelper):
    """Browse for NLF data"""
    bl_idname = "operator.findnlfdata"  # important since its how bpy.ops.import_test.some_data is constructed
    bl_label = "Find Data"

    # ImportHelper mixin class uses this
    filename_ext = ".json"

    filter_glob = StringProperty(
            default="*.json",
            options={'HIDDEN'},
            maxlen=255,  # Max internal buffer length, longer would be clamped.
            )

    # List of operator properties, the attributes will be assigned
    # to the class instance from the operator settings before calling.
    use_setting = BoolProperty(
            name="Example Boolean",
            description="Example Tooltip",
            default=True,
            )

    type = EnumProperty(
            name="Example Enum",
            description="Choose between two items",
            items=(('OPT_A', "First Option", "Description one"),
                   ('OPT_B', "Second Option", "Description two")),
            default='OPT_A',
            )

    def execute(self, context):
        return set_importpath(context, self.filepath, self.use_setting)
    
    
class op_CreateArmature(bpy.types.Operator):
    """Tooltip"""
    bl_idname = "object.create_armature"
    bl_label = "Create Armature"
    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = 0
        try:
            i=obj["nlf"]
        except: 
            i = 0
        return (i > 0)

    def execute(self, context):
        print('op_CreateArmature--------Start' ) 
        obj = context.active_object
         
        try:
          tof=obj["tof"] 
          frw=obj["frw"]
          incr = obj[nOB_FilterInc] 
          dName = "_F{0:1d}W{1:03d}S{2:02d} ".format(tof,frw,incr) 
        except:
          dName = "oops"
            
        try:
            rFrame = obj['start_frame']
        except:
            rFrame = 1
        aName = obj.name
                
        file = obj['inpath']+obj["infile"] 
        box = [0.0,0.0]
        path='{0:}{1:04d}.json'.format(file,rFrame)
        print(self.bl_idname,path)
        scalediv = obj["scaledidvisor"]
        arm_obj=readArmatureRestPos(path,aName,dName,scalediv)
        arm_obj['skeleton'] = obj['skeleton']
        arm_obj["nlf"] = 2
        try:
          arm_obj["~armature"] = obj["~armature"]
        except:
          arm_obj["~armature"] = "*none*" 
        obj["~armature"] = arm_obj.name
        print('op_CreateArmaturet-----------End' ) 
        return {'FINISHED'}

_filternames = ["RAW","Av","Med","KF5","AvN","KF9","KF3","Comb"]

class NLFPanel(bpy.types.Panel):
    """Creates a Panel in the Object properties window"""
    bl_label = "NLF"
    bl_idname = "OBJECT_PT_NLF"
    bl_space_type = 'PROPERTIES'
    bl_region_type = 'WINDOW'
    bl_context = "object"

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        i = -1
        if (obj.type == 'EMPTY'):
          try:
            i=obj["nlf"]
          except: 
            i = 0
        return (i in [0,1])


    def draw(self, context):
        layout = self.layout
        obj = context.active_object

        i = 0
        try:
            i=obj["nlf"]                            
        except: 
            i = 0
        if(i ==0): 
            row = layout.row()
            row.label(text="**HAVING SPEAKING NAME**")
            row = layout.row()
            row.operator("object.make_nlf_operator")
        else:
            row = layout.row()
            row.operator("operator.findnlfdata")
            try: 
                obj["inpath"]
            except:
                return

            row.operator("object.read_nlf_info")
            row.operator("object.import_nlf_operator")
            row = layout.row()
            row.prop(obj, '["%s"]' % ("start_frame"),text="start")  
            row.prop(obj, '["%s"]' % ("end_frame"),text="end")  
            row.prop(obj, '["%s"]' % (nOB_FilterInc),text="step")
            row.prop(obj, '["%s"]' % (nOB_ActionTimeScale),text="ATS")
            row = layout.row()
            row.prop(obj, '["%s"]' % (nOP_Box_X),text="MB_X")  
            row.prop(obj, '["%s"]' % (nOP_Box_Y),text="MB_Y")  
            row = layout.row()
            row.prop(obj, '["%s"]' % ("domirr"),text="mirror")

            row = layout.row()
            row.prop(obj, '["%s"]' % ("scaledidvisor"),text="ScaleDiv")  
            row.prop(obj, '["%s"]' % ("tof"),text="filter")  
            row.label(text="->{0}".format(_filternames[obj["tof"]]))
            #row.prop(obj, '["%s"]' % ("tof"),text="filter")  
            row.prop(obj, '["%s"]' % ("frw"),text="frw")  
            #row.operator("object.delete_joints_action")
            #row.operator("object.push_down_joints_action")
            if len(obj.children): 
              row = layout.row()
              row.operator(delete_childen.bl_idname)
              row.operator(delete_childen_actions.bl_idname)
              row = layout.row()
              row.operator(op_CreateArmature.bl_idname)
            row = layout.row()
            row.prop(obj, '["%s"]' % ("inpath"),text="path")


"""   
        row = layout.row()
        row.operator("object.pushtweak_operator")
"""    

classes = (
    make_nlf,
    read_nlf_info,
    import_nlf,
    import_nlf2D,
    NLFPanel,
    findNLFData,
    delete_childen_actions,
    delete_childen,
    op_CreateArmature
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    print('Import NLF register DONE')


def unregister():
    for cls in classes:
        bpy.utils.unregister_class(cls)
    
def main():
    register()

if __name__ == "__main__":
    #createArmature()
    register() 
else:
    register() 
    
    
