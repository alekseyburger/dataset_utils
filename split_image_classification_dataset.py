import os
import shutil
import random
import argparse

def split_dataset(src_dir, out_dir, prop):
    # Create train and val directories
    train_dir = os.path.join(out_dir, 'train')
    val_dir = os.path.join(out_dir, 'val')
    os.makedirs(train_dir, exist_ok=True)
    os.makedirs(val_dir, exist_ok=True)

    # Traverse each class subdirectory
    for class_name in os.listdir(src_dir):
        class_path = os.path.join(src_dir, class_name)
        if not os.path.isdir(class_path):
            continue

        # List all image files in the class directory
        image_files = [f for f in os.listdir(class_path) if os.path.isfile(os.path.join(class_path, f))]
        random.shuffle(image_files)

        # Split into train and validation sets
        split_index = int(len(image_files) * prop)
        train_files = image_files[:split_index]
        val_files = image_files[split_index:]

        # Create class subdirectories in train and val folders
        train_class_dir = os.path.join(train_dir, class_name)
        val_class_dir = os.path.join(val_dir, class_name)
        os.makedirs(train_class_dir, exist_ok=True)
        os.makedirs(val_class_dir, exist_ok=True)

        # Copy files to respective directories
        for file_name in train_files:
            shutil.copy(os.path.join(class_path, file_name), os.path.join(train_class_dir, file_name))
        for file_name in val_files:
            shutil.copy(os.path.join(class_path, file_name), os.path.join(val_class_dir, file_name))

    print(f"Dataset split completed. Training data in '{train_dir}', validation data in '{val_dir}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Split image dataset into training and validation sets.")
    parser.add_argument("src_dir", help="Source directory containing class subdirectories with images")
    parser.add_argument("out_dir", help="Output directory to store train and val splits")
    parser.add_argument("prop", type=float, help="Proportion of images to use for training (e.g., 0.8)")

    args = parser.parse_args()
    split_dataset(args.src_dir, args.out_dir, args.prop)
