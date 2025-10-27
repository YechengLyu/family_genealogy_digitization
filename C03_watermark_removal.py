import cv2
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import os

def remove_watermark(image_path, output_path, watermark_region=None):
    """
    去除图片中的水印文字
    
    参数:
    image_path: 输入图片路径
    output_path: 输出图片路径
    watermark_region: 水印区域 (x, y, width, height)，如果为None则尝试自动检测
    """
    
    # 读取图片
    img = cv2.imread(image_path)
    if img is None:
        print("无法读取图片，请检查文件路径")
        return
    
    # 转换为RGB格式
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # 如果未指定水印区域，尝试自动检测（这里需要根据实际情况调整）
    if watermark_region is None:
        # 通常水印在角落，这里假设在右下角
        height, width = img_rgb.shape[:2]
        watermark_region = (width//2 - 150, height//2 - 60 , 300 , 120)  # 调整这些参数
    
    x, y, w, h = watermark_region
    
        
    # 在指定水印区域，将颜色值大于 [100,100,100] 的像素替换为 [240,240,240]
    img_region = img_rgb[y:y+h, x:x+w].copy()
    # 创建掩码，找出RGB三个通道都大于100的区域
    mask = np.all(img_region > [100, 100, 100], axis=-1)
    # 将这些像素替换为 [240,240,240]
    img_region[mask] = [240, 240, 240]
    # 把处理后的区域放回原图
    result = img_rgb.copy()
    result[y:y+h, x:x+w] = img_region
    
    # 保存结果
    result_bgr = cv2.cvtColor(result, cv2.COLOR_RGB2BGR)
    cv2.imwrite(output_path, result_bgr)
    print(f"处理完成，结果已保存到: {output_path}")
    
    # # 显示原图和结果（可选）
    # plt.figure(figsize=(12, 6))
    
    # plt.subplot(1, 2, 1)
    # plt.imshow(img_rgb)
    # plt.title('原图')
    # plt.axis('off')
    
    # plt.subplot(1, 2, 2)
    # plt.imshow(result)
    # plt.title('去除水印后')
    # plt.axis('off')
    
    # plt.tight_layout()
    # plt.show()


def main(folder_path,output_folder_path):
    os.makedirs(output_folder_path, exist_ok=True)
    for file in os.listdir(folder_path):
        input_image = os.path.join(folder_path, file)
        output_image = os.path.join(output_folder_path, file)
        remove_watermark(input_image, output_image)
        print(f"Processed {file}")

if __name__ == "__main__":
    folder_path = "data\Book1_cropped"
    output_folder_path = "data\Book1_nowater"
    main(folder_path, output_folder_path)