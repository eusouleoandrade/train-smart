"""Junta fotos de tela em uma imagem só, para conferir de uma vez."""
from PIL import Image
def sheet(fs,out,h=1000,sc=.75):
    ims=[Image.open(f).convert('RGB') for f in fs];W=int(390*sc)+10;m=Image.new('RGB',(W*len(ims),h),'gray')
    for i,im in enumerate(ims):
        im=im.resize((int(im.width*sc),int(im.height*sc)));m.paste(im.crop((0,0,im.width,min(h,im.height))),(i*W,0))
    m.save(out)
