from pypdf import PdfReader
from pdfreader import PDFDocument
from PIL import Image


class DocProcessor:

    def __init__(self, filename):
        self.reader = PdfReader(filename)
        self.doc = PDFDocument(open(filename, "rb"))
    
    def outputText(self, outputFilepath, rangeLower = 0, rangeUpper = 999):
        with open(outputFilepath, "wb") as file:
            for i in range(rangeLower, min(rangeUpper, len(self.reader.pages))):
                self.__outputTextPage(file, i)

    def __outputTextPage(self, outputFile, pageNumber):
        outputFile.write(self.reader.pages[pageNumber].extract_text().encode('utf-8'))
        for i, image_file_object in enumerate(self.reader.pages[pageNumber].images):
            print("image found")

    def getInlineImages(self, pageNumber):
        for page in self.doc.pages():
            dct = page.Resources.XObject
            if dct != None:
                for key in dct.keys():
                    xobj = page.Resources.XObject[key]
                    # print(type(xobj))
                    try:
                        pil_image = xobj.to_Pillow()
                        print("pillow")
                        pil_image.save(key+".png")
                        print('saved')
                    except TypeError:
                        print(type(xobj), dct)
                        continue

# dp = DocProcessor("data/Doc1.pdf")
# dp.outputText("processed_docs/CS229_out.txt",rangeLower = 0,rangeUpper = 37)
# print("output")

# dp = DocProcessor("data/CS229 ML.pdf")
# dp.getInlineImages(7)

from pypdf import PdfReader

reader = PdfReader("data/CS229 ML.pdf")
im = (
    reader.pages[7]["/Resources"]["/XObject"]["/Im2"]
    .decode_as_image()
)

im.save("out-annotation-image.png")