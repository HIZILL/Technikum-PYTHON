from random import randint
import random
from PIL import Image, ImageDraw
x =  randint(2,7)
y =  randint(2,7)
ax =  randint(0,9)
ay =  randint(0,9)
px =  randint(0,9)
py =  randint(0,9)
ox =  randint(0,9)
oy =  randint(0,9)
klucz = [x,y]
pole = [[x-1,y-1],[x-1,y],[x-1,y+1],[x+1,y-1],[x+1,y],[x+1,y+1],[x,y-1],[x,y+1]]
anagram = [ax,ay]
palindrom = [px, py]
obraz = [ox,oy]
gracz = [0,0]
obrazy = []
plansza = [['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]']]
plansza[x][y] = '[🪙]'
plansza[ax][ay] = '[🪞]'
plansza[px][py] = '[💀]'
plansza[ox][oy] = '[📷]'
plansza[gracz[0]][gracz[1]] = "[😀]"
wygrana = False
rev = False
inny = False
def rys():
  if not rev:
    for x in plansza:
     print(x[0]+" "+x[1]+" "+x[2]+" "+x[3]+" "+x[4]+" "+x[5]+" "+x[6]+" "+x[7]+" "+x[8]+" "+x[9])
  else:
    for x in plansza:
     print(x[9]+" "+x[8]+" "+x[7]+" "+x[6]+" "+x[5]+" "+x[4]+" "+x[3]+" "+x[2]+" "+x[1]+" "+x[0])

def odleglosc():
  odleglosc = str(x+y)
  print("Minimalna ilość kroków do celu: "+odleglosc)

def draw_gradient(im, *colours, direction="diagonal"):
    def _interpolate(start, end):
        diffs = [(t - f) / lines for f, t in zip(start, end)]
        for i in range(lines):
            yield [round(value + (diff * i)) for value, diff in zip(start, diffs)]

    draw = ImageDraw.Draw(im)

    if direction == "horizontal":
        lines = im.width // (len(colours) - 1)
    elif direction == "vertical":
        lines = im.height // (len(colours) - 1)
    else:
        lines = (im.width * 2) // len(colours)

    line_number = 0

    for i in range(len(colours) - 1):
        for colour in _interpolate(colours[i], colours[i + 1]):
            if direction == "horizontal":
                draw.line([(line_number, 0), (line_number, im.height)], tuple(colour), width=1)
            elif direction == "vertical":
                draw.line([(0, line_number), (im.width, line_number)], tuple(colour), width=1)
            else:
                draw.line([(line_number, 0), (0, line_number)], tuple(colour), width=1)

            line_number += 1

    return im


def greyscale(im):
    return im.convert("L")


def pride(im, direction="diagonal"):
    grad = Image.new("RGBA", im.size, color=(0, 0, 0, 0))
    colours = (
        (240,   1,   0),
        (255, 128,   0),
        (255, 255,   0),
        (  0, 121,  64),
        ( 64,  65, 255),
        (161,   0, 193),
    )
    grad = draw_gradient(grad, *colours, direction=direction)
    grad.putalpha(127)
    return Image.alpha_composite(im, grad)

odleglosc()
rys()
while not wygrana:
  for x in pole:
    plansza[x[0]][x[1]] = '[🔥]'
    if gracz[0] == x[0] and gracz[1] == x[1]:
      print("CIEPŁO")
      plansza[x[0]][x[1]] = '[😀]'
  kierunek = input("w/a/s/c:  ")
  if(kierunek == 'w'):
    plansza[gracz[0]][gracz[1]] = "[❌]"
    gracz[0] += -1;
  elif(kierunek == 's'):
    plansza[gracz[0]][gracz[1]] = "[❌]"
    gracz[0] += 1;
  elif(kierunek == 'a'):
    plansza[gracz[0]][gracz[1]] = "[❌]"
    gracz[1] += -1;
  elif(kierunek == 'd'):
    plansza[gracz[0]][gracz[1]] = "[❌]"
    gracz[1] += 1;

  plansza[gracz[0]][gracz[1]] = "[😀]"



  if gracz[0] == klucz[0] and gracz[1] == klucz[1]:
    wygrana = True
    plansza[gracz[0]][gracz[1]] = "[😍]"
  elif gracz[0] == anagram[0] and gracz[1] == anagram[1]:
    plansza[gracz[0]][gracz[1]] = "[🌱]"
    plansza[gracz[0]][gracz[1]] = "[😢]"
    rev = True
    rys()
  elif gracz[0] == palindrom[0] and gracz[1] == palindrom[1]:
    plansza = [['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]'],['[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]','[🌱]']]
    x =  randint(2,7)
    y =  randint(2,7)
    ax =  randint(0,9)
    ay =  randint(0,9)
    px =  randint(0,9)
    py =  randint(0,9)
    gx =  randint(0,9)
    gy =  randint(0,9)
    ox =  randint(0,9)
    oy =  randint(0,9)
    klucz = [x,y]
    pole = [[x-1,y-1],[x-1,y],[x-1,y+1],[x+1,y-1],[x+1,y],[x+1,y+1],[x,y-1],[x,y+1]]
    anagram = [ax,ay]
    palindrom = [px, py]
    obraz = [ox,oy]
    plansza[x][y] = '[🪙]'
    plansza[ax][ay] = '[🪞]'
    plansza[px][py] = '[💀]'
    plansza[ox][oy] = '[📷]'
    gracz = [gx,gy]
    plansza[gracz[0]][gracz[1]] = "[😢]"
    odleglosc()
    rys()
  elif gracz[0] == obraz[0] and gracz[1] == obraz[1]:
    if len(obrazy) == 9:
      wygrana = True
    while inny:
      obr = randint(1,10)
      if not obr in obrazy:
        inny = False

    img = "/content/zdj1/obr"+str(obr)+".jpg"
    with Image.open(img) as im:
      im = im.convert("RGBA")
      pride_im = pride(im, direction="vertical")
      pride_im.save("/content/zdj2/obr"+str(obr)+"-pride.png")
      pride_im.show()
    plansza[ox][oy] = '[😀]'
    ox =  randint(0,9)
    oy =  randint(0,9)
    obraz = [ox,oy]
    plansza[ox][oy] = '[📷]'
    obrazy.append(im)
    inny = True
    rys()
  else:
    rys()

rys()
print("Wygrana")