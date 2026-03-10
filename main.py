from herencia2.pez import Pez
from herencia2.perro import Perro
from herencia2.gato import Gato
def main():
    print("*************************")
    pz=Pez("carcharodon carcharias ","tiburon blanco ", 8)
    print(pz)
    pz.respirara()
    pz.nadar()
    print("*************************")
    prr=Perro("canis lupuz familiaris ", "pitbull ", 330 )
    print(prr)
    prr.respirara()
    prr.ladra()
    print("*************************")
    gt=Gato("felis catus ", "Maine Coon ", 40)
    print(gt)
    gt.respirara()
    gt.maullar()
if __name__=='__main__':
    main()