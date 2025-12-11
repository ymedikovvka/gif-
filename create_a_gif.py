import imageio.v3 as medi


filenames = ['cat1.png','cat2.png']
images = []

for filename in filenames:
    images.append(medi.imread(filename))

medi.imwrite('catslol.gif', images, duration = 500, loop = 0)
