import os, shutil
from annotations import annotation_get_class
import xml.etree.ElementTree as ET
import argparse

parser = argparse.ArgumentParser(description="Process input and output directories.")
parser.add_argument("in_dir", help="Path to the input directory")
parser.add_argument("out_dir", help="Path to the output directory")

args = parser.parse_args()

in_dir = args.in_dir
out_dir = args.out_dir

print(f"Input directory: {in_dir}")
print(f"Output directory: {out_dir}")

# Example: create output directory if it doesn't exist
os.makedirs(out_dir, exist_ok=True)


def xml_to_dict(element):
    """Recursively converts an XML element and its children into a dictionary."""
    data = {}
    for child in element:
        if len(child) > 0:
            data[child.tag] = xml_to_dict(child)
        else:
            data[child.tag] = child.text
    return data

annotations_dir = os.path.join(in_dir, 'Annotations')
image_dir = os.path.join(in_dir, 'JPEGImages')

# Example: create output directory if it doesn't exist
os.makedirs(out_dir, exist_ok=True)

classes = dict()

for annotations_root, dirs, files in os.walk(annotations_dir):
    for file in files:
        # build the path to annitation XML file
        annotation_path = os.path.join(annotations_root, file)
        # Parse the XML file
        tree = ET.parse(annotation_path)
        xml_obj = tree.getroot()
        # # Convert to dictionary
        annotation_dict = xml_to_dict(xml_obj)
        # # Get the target dictionary
        # target = annotation_dict['object']['name']
        target = annotation_get_class(xml_obj)
        if target not in classes:
            classes[target] = 0
        target_dir = os.path.join(out_dir, target)
        # Create target directory if it doesn't exist
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)
        classes[target] += 1
        image_path = os.path.join(image_dir, annotation_dict['filename'])
        shutil.copy(image_path, target_dir)

if __name__ == "__main__":
    print(classes)