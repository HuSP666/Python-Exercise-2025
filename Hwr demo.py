# coding: utf-8
from PIL import Image, ImageFont

from handright import Template, handwrite

text = "好好先生也要好好学习，ok?"
template = Template(
    background=Image.new(mode="1", size=(1024, 2048), color=1),
    font=ImageFont.truetype(r"C:\Users\Hu\AppData\Local\Microsoft\Windows\Fonts\阿美手写体.ttf",size=100),
)
images = handwrite(text, template)
for im in images:
    assert isinstance(im, Image.Image)
    im.show()
