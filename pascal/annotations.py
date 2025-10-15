def annotation_print(element):
    print(f'tag:{element.tag} attrib:{element.attrib} text:{element.text.strip() if element.text else ""}')

def annotation_coordinate(obj):
    coordinate = 0.0
    if obj.text:
         coordinate = float(obj.text.strip())
    return coordinate

def annotation_square(obj):
    objparam = dict()
    for element in obj:
        objparam[element.tag] = annotation_coordinate(element)

    height = 0.0
    width = 0.0
    if 'xmax' in objparam and 'xmin' in objparam:
        width = objparam['xmax'] - objparam['xmin']
    if 'xmax' in objparam and 'xmin' in objparam:
        height = objparam['ymax'] - objparam['ymin']
    return height*width

def annotation_recognize(obj):
    objparam = dict()
    for element in obj:
        if element.tag == 'name':
            objparam[element.tag] =  element.text.strip() if element.text else ""
        elif element.tag == 'bndbox':
            objparam[element.tag] = annotation_square(element)
    return objparam

def annotation_get_class(element):
    class_array = []
    for child in element:
        if child.tag == 'object':
            class_array.append(annotation_recognize(child))
    class_dict = {}
    for objparam in class_array:
        name = objparam['name']
        if name not in class_dict:
            class_dict[name] = 0
        class_dict[name] += objparam['bndbox']


    return max(class_dict, key=class_dict.get)

if __name__ == "__main__":
    annotation_path = 'pascal-voc-2012/VOC2012_test/VOC2012_test/Annotations/2007_000033.xml'