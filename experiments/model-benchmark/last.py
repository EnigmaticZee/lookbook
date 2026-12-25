from talk import *; import motion
SRC['foxlong']=('setA/pictures/foxstand__gpt26__t1',(.18,.17,.80),'setA/voice/f5__v3__t1.mp3')
EX['foxlong']='The man in the coat is the one speaking. As he begins the quote his hand by the table lifts a little and opens, palm up, stays low, then settles. The other hand holding the red book stays still.'
if not Path('refs/talk_foxlong.jpg').exists():
    import shutil; shutil.copy('refs/talk_fox.jpg','refs/talk_foxlong.jpg')
d=prep('foxlong',None,SRC['foxlong'][2]) if False else None
import subprocess
o='refs/talk_foxlong.wav'
if not Path(o).exists(): subprocess.run(['ffmpeg','-v','error','-y','-i',SRC['foxlong'][2],'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,adelay=300:all=1,apad=pad_dur=0.4','-ac','1','-ar','44100',o],check=True)
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o]))
many([job('foxlong','heygen',D),job('foxlong','h3turbo',min(D,10)),job('foxlong','klingav',D),job('fox','heygen',3.674263,3),job('fox','h3turbo480',3.674263,2),job('tariq','heygen',5.998776,3)])
