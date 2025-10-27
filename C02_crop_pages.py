import os
from PIL import Image
from glob import glob
from pathlib import Path


def main():
    # 设置图片文件夹路径
    folder_path = Path(r"C:\WebScreenshots\Book1")
    file_list = glob(str(folder_path / "*.png"))

    # 按页码重新排序文件列表
    def extract_page_idx(filename):
        try:
            # 假设文件名的格式是 ..._<page_idx>.png
            name = os.path.basename(filename)
            idx_part = name.split("_")[1]
            idx_str = os.path.splitext(idx_part)[0]
            return int(idx_str)
        except Exception:
            return float("inf")  # 无法解析的文件放在最后

    file_list = sorted(file_list, key=extract_page_idx)

    # 创建输出文件夹（裁剪后的图片保存路径）
    output_folder_path = folder_path.parent / (folder_path.name + "_cropped")
    os.makedirs(output_folder_path, exist_ok=True)

    page = 0
    for idx, file_path in enumerate(file_list):
        img = Image.open(file_path)

        # 第一张和最后一张图片：只裁剪中间部分（去除左右各1/4）
        if idx == 0 or idx == len(file_list) - 1:
            page += 1
            width, height = img.size
            crop_box = (width // 4, 0, width * 3 // 4, height)
            cropped_img = img.crop(crop_box)
            output_path = output_folder_path / f"page_{page}.png"
            cropped_img.save(output_path)

        # 其他图片：裁剪成左右两部分（各占一半）
        else:
            width, height = img.size
            mid_x = width // 2
            left_crop = img.crop((0, 0, mid_x, height))
            right_crop = img.crop((mid_x, 0, width, height))

            page += 1
            left_output_path = output_folder_path / f"page_{page}.png"
            left_crop.save(left_output_path)

            page += 1
            right_output_path = output_folder_path / f"page_{page}.png"
            right_crop.save(right_output_path)

        print(f"Cropped {page} pages")  # 输出已裁剪的页数

if __name__ == "__main__":
    main()