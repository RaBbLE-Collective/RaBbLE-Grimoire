import sys,time,importlib.util,serial,hashlib
sys.path.insert(0,'/home/rabble/RaBbLE-Collective/RaBbLE-Pocket/ops')
spec=importlib.util.spec_from_file_location('ps','/home/rabble/RaBbLE-Collective/RaBbLE-Pocket/ops/pocket-shot.py');ps=importlib.util.module_from_spec(spec);spec.loader.exec_module(ps)
import json,base64
pose=sys.argv[1] if len(sys.argv)>1 else 'rest'
out=sys.argv[2] if len(sys.argv)>2 else 'parity/real_dock.png'
with serial.Serial('/dev/ttyACM0',115200,timeout=0.5) as s:
    ps.wait_ready(s,30)
    try:
        for l in ['>orbit=close','>entity.imu=dock','>entity.pose='+pose]:
            s.write((l+'\n').encode());time.sleep(0.4)
        time.sleep(0.4);s.write(b'>entity.imu=dock\n');time.sleep(0.3);s.reset_input_buffer()
        s.write(b'>shot\n');end=time.time()+30
        while True:
            l=ps.read_line(s,end)
            if l.startswith('@shot '):break
        meta=json.loads(l[6:])
        if 'error' in meta: raise SystemExit(meta['error'])
        parts=[]
        while True:
            l=ps.read_line(s,end)
            if l=='@shot.end':break
            if l.startswith('@') or l.startswith(('I (','W (','E (')):continue
            parts.append(l)
        data=base64.b64decode(''.join(parts))
        assert hashlib.sha256(data).hexdigest()==meta['sha256']
        ps.to_png(meta,data,out);print('ok',out)
    finally:
        s.write(b'>entity.imu=live\n');time.sleep(0.3)
