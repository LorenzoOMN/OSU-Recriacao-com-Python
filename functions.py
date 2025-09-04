
def clean_floats(big_floats):
    return [int(float('%.3f' % elem) * 1000) for elem in big_floats]

def last_passed(beats, width, height):
    for beat in range(len(beats)):
        if(beats[beat][3] == "running"):
            return beats[beat][1],(beats[beat][4][0], beats[beat][4][1] + (10 * height) / 100),beat
    return None,None,None

def myround(x, base, prec=1):
  return round(base * round(float(x)/base),prec)

def med(list):
    return sum(list) / len(list)
