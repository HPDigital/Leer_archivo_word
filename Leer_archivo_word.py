"""
Leer_archivo_word
"""

#!/usr/bin/env python
# coding: utf-8

# In[1]:


from docx import Document

def leer_archivo_word(ruta_archivo):
    documento = Document(ruta_archivo)
    contenido = []

    for parrafo in documento.paragraphs:
        contenido.append(parrafo.text)

    return "\n".join(contenido)

ruta_archivo = r"C:\Users\HP\Desktop\PROPUESTAS DE DIPLOMADO\PROPUESTAS DE DIPLOMADO A POS-GRADO\Ficha Técnica desagregada.docx"
contenido = leer_archivo_word(ruta_archivo)
print(contenido)


# In[ ]:






if __name__ == "__main__":
    pass
