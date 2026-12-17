import sys
from PIL import Image, ExifTags, ImageOps, UnidentifiedImageError

def coords(dms):
    lat = dms[2]
    latitude = float(lat[0] + lat[1]/60 + lat[2]/3600)
    lon = dms[4]
    longitude = float(lon[0] + lon[1]/60 + lon[2]/3600)
    if "S" in dms[1]:
        latitude = -latitude
    if "W" in dms[3]:
        longitude = -longitude

    return latitude, longitude

def gps_data(exif):
    gps_info = exif.get_ifd(ExifTags.IFD.GPSInfo)
    try:
        lat, lon = coords(gps_info)
        print(f"Coordinates: {lat}, {lon} \n")
    except KeyError:
        print("No gps data found!!")

def device_data(exif):
    device_name = exif.get(ExifTags.Base.Make, "unknown")
    device_model = exif.get(ExifTags.Base.Model, "unknown")
    software_used = exif.get(ExifTags.Base.Software, "unknown")
    date_time = exif.get(ExifTags.Base.DateTime, "unknown")

    print(f"\nDevice name: {device_name}\nDevice model: {device_model}")
    print(f"Software used: {software_used}\nLast modified: {date_time}\n")

def stripper(img, output_name):
    new_image = ImageOps.exif_transpose(img)
    new_image.save(output_name)

if __name__ == '__main__':
    try:
        img = Image.open(input("Enter the image's name with format: "))
    except FileNotFoundError:
        print("file not found!!\n")
        sys.exit()
    except UnidentifiedImageError:
        print("Please use an image file!!\n")
        sys.exit()

    exif = img.getexif()

    device_data(exif)
    
    gps_data(exif)
    
    strip = input("strip this photo(y/n): ")
    match strip.lower():
        case "y":
            try:
                stripper(img, input("Enter name for new file with format: "))
            except (ValueError, KeyError):
                print("Please enter proper format!!")
            except OSError:
                print("This image has transparency, save it as .png instead")
        case "n":
            pass
        case _:
            print("please type y or n")
