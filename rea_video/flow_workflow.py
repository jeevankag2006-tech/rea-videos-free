"""Jeevan V edition: optional external Flow CLI orchestration.
Never handles browser cookies, credentials, or direct private API requests.
"""
from __future__ import annotations
import argparse
import json
import pathlib
import shutil
import subprocess
import sys
from dataclasses import dataclass

@dataclass(frozen=True)
class Scene:
    duration: int
    prompt: str
    max_credits: int

def load_manifest(path):
    doc = json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
    if not isinstance(doc, dict) or not isinstance(doc.get('scenes'), list) or not doc['scenes']:
        raise ValueError('Manifest requires a nonempty scenes array')
    style = doc.get('style', '')
    if not isinstance(style, str): raise ValueError('style must be text')
    result = []
    for item in doc['scenes']:
        d, p, c = item['duration'], item['prompt'], item['max_credits']
        if type(d) is not int or not 3 <= d <= 15: raise ValueError('duration must be 3–15 seconds')
        if not isinstance(p, str) or not p.strip(): raise ValueError('empty prompt')
        if type(c) is not int or c < 1: raise ValueError('max_credits must be a positive integer')
        result.append(Scene(d, (style+'\n'+p).strip(), c))
    return result

def command(scene, folder, resolution):
    return ['gflow','video','t2v',scene.prompt,'--model','omni-1.2-flash','--aspect','9:16',
            '--duration',str(scene.duration),'--resolution',resolution,'--count','1',
            '--max-credits',str(scene.max_credits),'--out-dir',str(folder)]

def check_tool(name):
    if not shutil.which(name): raise RuntimeError(f'{name} not installed; see docs/MAC-SETUP.md')

def probe(path):
    r = subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)],check=True,capture_output=True,text=True)
    data=json.loads(r.stdout)
    if not any(s.get('codec_type')=='video' for s in data['streams']): raise ValueError(f'No video: {path}')
    return data

def generate(scenes, root, resolution, limit, budget, execute):
    selected = scenes[:limit] if limit else scenes
    total = sum(x.max_credits for x in selected)
    print(f'{len(selected)} scenes | target {sum(x.duration for x in selected)} seconds | sum of per-request credit caps: {total}',flush=True)
    if not execute:
        for i,s in enumerate(selected,1): print(f'{i:02d} | {s.duration}s | cap {s.max_credits} | {s.prompt[:100]}')
        print('Dry run only. No generation requests submitted.'); return
    if budget is None or budget < total: raise ValueError(f'Pass --budget at least {total} to explicitly authorize this batch')
    for tool in ('gflow','ffprobe'): check_tool(tool)
    root.mkdir(parents=True,exist_ok=True)
    # Refuse a changed manifest in an existing output directory to avoid mixing stories.
    signature={'resolution':resolution,'scenes':[s.__dict__ for s in scenes]}
    spec=root/'manifest.lock.json'
    if spec.exists() and json.loads(spec.read_text()) != signature: raise ValueError('Output folder belongs to a different manifest; use a new --out')
    if not spec.exists():
        with spec.open('x') as f: json.dump(signature,f,ensure_ascii=False,indent=2)
    for i,s in enumerate(selected,1):
        final=root/f'scene_{i:02d}.mp4'; folder=root/f'job_{i:02d}'; pending=root/f'pending_{i:02d}'
        if final.exists(): probe(final); print(f'Skip scene {i}: already saved'); continue
        folder.mkdir(exist_ok=True)
        videos=list(folder.rglob('*.mp4'))
        if len(videos)==1:
            probe(videos[0]); shutil.copy2(videos[0],final); pending.unlink(missing_ok=True); continue
        if pending.exists() or videos: raise RuntimeError(f'Scene {i} may have consumed credits; inspect Flow and {folder} before clearing {pending.name}')
        with pending.open('x') as f: f.write('Request may be submitted; do not auto-retry.\n')
        print(f'Generating scene {i}/{len(selected)}',flush=True)
        subprocess.run(command(s,folder,resolution),check=True)
        videos=list(folder.rglob('*.mp4'))
        if len(videos)!=1: raise RuntimeError(f'Expected one output in {folder}; inspect before retry')
        probe(videos[0]); shutil.copy2(videos[0],final); pending.unlink(); print(f'Saved {final}',flush=True)

def assemble(root, scenes, output, resolution):
    for tool in ('ffmpeg','ffprobe'): check_tool(tool)
    if output.exists(): raise ValueError('Output already exists; choose another --output-file')
    w,h=(360,640) if resolution=='360p' else (720,1280)
    playlist=[]
    work=root/'normalized'; work.mkdir(exist_ok=True)
    for i,scene in enumerate(scenes,1):
        src=root/f'scene_{i:02d}.mp4'; target=work/f'{i:02d}.mp4'
        data=probe(src)
        audio=any(s.get('codec_type')=='audio' for s in data['streams'])
        cmd=['ffmpeg','-nostdin','-v','error','-y','-i',str(src)]
        if not audio: cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
        cmd+=['-map','0:v:0','-map','0:a:0' if audio else '1:a:0','-vf',f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration={scene.duration}', '-af','apad','-t',str(scene.duration),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-ac','2',str(target)]
        subprocess.run(cmd,check=True); playlist.append(f"file '{target.name}'")
    manifest=work/'concat.txt'; manifest.write_text('\n'.join(playlist)+'\n')
    output.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-n','-f','concat','-safe','0','-i',str(manifest),'-c','copy','-movflags','+faststart',str(output)],check=True)
    print(f'Saved {output}')

def main(argv=None):
    ap=argparse.ArgumentParser(prog='rea-flow',description='Credit-aware Google Flow batch generation via optional third-party gflow-cli')
    sub=ap.add_subparsers(dest='action',required=True)
    for action in ('plan','generate','assemble'):
        p=sub.add_parser(action); p.add_argument('manifest',type=pathlib.Path); p.add_argument('--out',type=pathlib.Path,default=pathlib.Path('out/flow')); p.add_argument('--resolution',choices=['360p','720p'],default='360p')
        if action in ('plan','generate'):
            p.add_argument('--first',type=int)
            if action=='generate':
                p.add_argument('--budget',type=int)
                p.add_argument('--execute',action='store_true',help='submit credit-consuming requests')
        else: p.add_argument('--output-file',type=pathlib.Path,required=True)
    args=ap.parse_args(argv)
    try:
        scenes=load_manifest(args.manifest)
        if args.action=='assemble': assemble(args.out.resolve(),scenes,args.output_file.resolve(),args.resolution)
        else:
            if args.first is not None and not 1<=args.first<=len(scenes): raise ValueError('--first must be between 1 and scene count')
            generate(scenes,args.out.resolve(),args.resolution,args.first,getattr(args,'budget',None),args.action=='generate' and args.execute)
    except (ValueError,RuntimeError,KeyError,OSError,subprocess.CalledProcessError) as e:
        print(f'Error: {e}',file=sys.stderr); return 1
    return 0

if __name__=='__main__': raise SystemExit(main())
