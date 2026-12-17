# Sofa Fluff entry: copies the cartoon to the output.
# Dog covered in fluff, sofa exploded, total denial.
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(os.path.join(here, "cartoon.jpg"),
                    os.path.join(out, "entry.jpg"))

if __name__ == "__main__":
    main()
