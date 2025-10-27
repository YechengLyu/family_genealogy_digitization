import pyautogui
import time
import os
from PIL import Image
import keyboard

def take_screenshot(save_path, filename,region):
    """Take a screenshot and save it to the specified path"""
    # 如果目录不存在则创建目录
    os.makedirs(save_path, exist_ok=True)
    
    # 生成带时间戳的文件名（备用）
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    full_path = os.path.join(save_path, f"{filename}.png")
    
    # 截取指定区域的屏幕截图
    screenshot = pyautogui.screenshot(region=region)
    screenshot.save(full_path)
    print(f"Screenshot saved: {full_path}")
    return full_path

def click_next_button(button_position=None):
    """Simulate mouse click on the next button"""
    if button_position:
        # 如果提供了特定位置
        x, y = button_position
    else:
        # 如果没有提供位置，使用当前鼠标位置
        x, y = pyautogui.position()
    
    # 移动到指定位置并点击
    pyautogui.moveTo(x, y, duration=0.1)
    pyautogui.click()
    print(f"Clicked at position: ({x}, {y})")
    
    # 等待页面加载
    time.sleep(1)

def is_page_same(prev_screenshot, current_screenshot, threshold=0.95):
    """Compare two screenshots to check if the page is the same"""
    # 这是简单的实现 - 生产环境可能需要更复杂的比较
    # 建议使用OpenCV等图像比较库
    
    if prev_screenshot is None:
        return False
    
    # 打开图片
    img1 = Image.open(prev_screenshot)
    img2 = Image.open(current_screenshot)
    
    # 如果需要则转换为RGB格式
    if img1.mode != img2.mode:
        return False
    
    # 获取图片数据
    pixels1 = list(img1.getdata())
    pixels2 = list(img2.getdata())
    
    # 计算相似度（比较像素是否相同）
    total_pixels = len(pixels1)
    same_pixels = sum(1 for i in range(total_pixels) if pixels1[i] == pixels2[i])
    similarity = same_pixels / total_pixels
    
    return similarity > threshold

def main():
    # 配置参数
    # time.sleep(3)
    save_path = r"C:\WebScreenshots"  # 修改为你想要的保存路径
    os.makedirs(save_path,exist_ok=True)
    filename_prefix = "page"
    next_button_position = None  # 如果知道精确位置，设置为 (x, y)
    
    print("Web Page Automation Script")
    print("=" * 30)
    print("Instructions:")
    print("1. Make sure the target webpage is open and visible")
    print("2. Position your mouse over the 'Next' button")
    print("3. Press 's' to start the automation")
    print("4. Press 'q' at any time to quit")
    print("=" * 30)
    
    # 等待用户将鼠标移动到"下一页"按钮并开始
    print("Position your mouse over the 'Next' button and press 's' to start...")
    keyboard.wait('s')
    
    if next_button_position is None:
        # 获取当前鼠标位置作为"下一页"按钮的位置
        next_button_position = pyautogui.position()
        print(f"Next button position set to: {next_button_position}")
    
    previous_screenshot = None
    page_count = 0


    # 等待用户将鼠标移动到左上角并开始
    print("Position your mouse over the topleft and press 'a' to start...")
    keyboard.wait('a')

    top_left = pyautogui.position()

    # 等待用户将鼠标移动到右下角并开始
    print("Position your mouse over the bottomright and press 'd' to start...")
    keyboard.wait('d')
    botom_right = pyautogui.position()


    # 倒计时5秒
    for countdown in range(5):
        print(f"count down: {5-countdown} sec ")
        time.sleep(1)
    
    try:
        while True:
            # 检查退出命令
            if keyboard.is_pressed('q'):
                print("Quit command received. Stopping automation.")
                break
            
            # 步骤1：截取屏幕截图
            current_screenshot = take_screenshot(save_path, f"{filename_prefix}_{page_count+1}",(top_left[0],top_left[1],botom_right[0]-top_left[0],botom_right[1]-top_left[1]))
            page_count += 1
            
            # 步骤2：检查页面是否与上一页相同（已达到分页末尾）
            if is_page_same(previous_screenshot, current_screenshot):
                print("Reached the end of pagination. Stopping automation.")
                break
            
            # 步骤3：点击下一页按钮
            click_next_button(next_button_position)
            
            # 更新上一张截图
            previous_screenshot = current_screenshot
            
            # 可选：在每次迭代之间添加短暂延迟
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nAutomation interrupted by user.")
    except Exception as e:
        print(f"An error occurred: {e}")
    
    print(f"Automation completed. Captured {page_count} pages.")  # 自动化完成，已捕获X页

if __name__ == "__main__":
    main()