import subprocess, os
C="/tmp/claude-0/-home-user-meu-projeto/0fef2324-57b4-5f03-998b-54742698a714/scratchpad/port/comp/"
IMG="/home/user/meu-projeto/planilhas/portfolio/img/"
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BASE="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1,fps=30"
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
def txt(name,s):
    p=f"{name}.txt"; open(p,"w").write(s); return p
def dt(tf,font,size,y,box=True):
    b=":box=1:boxcolor=black@0.55:boxborderw=18" if box else ""
    return f"drawtext=fontfile={font}:textfile={tf}:fontcolor=white:fontsize={size}:x=(w-text_w)/2:y={y}:line_spacing=8:expansion=none{b}"
segs=[]
def still(name,img,lines,t=3.5,big=None):
    vf=BASE
    if big: vf+=","+dt(txt(name+"b",big),FB,60,"h*0.30")
    vf+=","+dt(txt(name,lines),FR if big else FB,36,"h*0.74")
    vf+=",fade=in:st=0:d=0.4,fade=out:st=%.2f:d=0.4"%(t-0.4)
    out=f"{name}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-t",str(t),"-i",IMG+img,"-vf",vf,"-c:v","libx264","-preset","fast","-crf","23","-pix_fmt","yuv420p",out],check=True)
    segs.append(out)
def clip(name,f,cap,start=0.3,t=7):
    d=dur(C+f); st=max(0,min(d*start,d-t-0.2)); t=min(t,d-0.2)
    vf=BASE+","+dt(txt(name,cap),FB,40,"h*0.84")+",fade=in:st=0:d=0.3,fade=out:st=%.2f:d=0.3"%(t-0.3)
    out=f"{name}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-ss","%.2f"%st,"-t","%.2f"%t,"-i",C+f,"-an","-vf",vf,"-c:v","libx264","-preset","fast","-crf","23","-pix_fmt","yuv420p",out],check=True)
    segs.append(out)
still("s00","selfie.jpg","Gestão de Pecuária\nFazenda Santa Adriana II\nNova Mutum – MT",4,big="João Lucas\nLima de Souza")
still("s01","n8.jpg","IATF 2026/2027\n366 vacas com diagnóstico\n70,8% de prenhez",4)
still("s02","capim225.jpg","Pastagem formada\ncapim com 2,25 m",3)
clip("c01","vf1.mp4","Confinamento",0.3)
clip("c02","vf2.mp4","Trato no cocho com vagão",0.4)
clip("c03","vf3.mp4","Conferência da ração",0.2,6)
still("s03","n9.jpg","Controle de qualidade\nda dieta",3)
clip("c04","vf5.mp4","Manejo no curral",0.1)
clip("c05","wf10.mp4","Exame da tropa",0.6)
still("s04","16.jpg","Sanidade: ferida tratada\ne cicatrizada",3)
still("s05","pneu.jpg","Animal recuperado de\ndoença respiratória",3)
still("s06","s1.jpg","Silagem\ncompactação do silo",3)
clip("c06","vf6.mp4","Operação de pá carregadeira",0.3)
clip("c07","wf2.mp4","Plantio com piloto automático",0.35)
clip("c08","wf4.mp4","Plantio noturno",0.4,6)
clip("c09","wf8.mp4","Colheita",0.1,6)
clip("c10","vf7.mp4","Equipe de máquinas no campo",0.45)
still("s07","15.jpg","E os projetos não param",3)
still("s08","12.jpg","Trabalho, controle e resultado.",4,big="João Lucas\n(65) 98126-3384")
open("list.txt","w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","list.txt","-c","copy","-movflags","+faststart","/home/user/meu-projeto/planilhas/portfolio/Video_Portfolio_Joao_Lucas.mp4"],check=True)
