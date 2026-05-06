import re
import requests
import pyperclip

def extract_and_copy_url(url, target_field):
    try:
        # 获取网页内容
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # 检查请求是否成功
        html_content = response.text
        
        # 构建正则表达式模式，匹配目标字段后的网址
        # 假设网址格式为http/https开头，由字母、数字、符号组成
        pattern = re.compile(f'{re.escape(target_field)}[:：]?\\s*(https?://[^\\s"\'<]+)')
        match = pattern.search(html_content)
        
        if match:
            extracted_url = match.group(1)
            pyperclip.copy(extracted_url)
            print(f"成功提取并复制到剪贴板：{extracted_url}")
            return extracted_url
        else:
            print(f"未找到 '{target_field}' 字段后的网址")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"网络请求错误：{e}")
    except Exception as e:
        print(f"处理错误：{e}")

# 使用
if __name__ == "__main__":
    target_website = "https://v2cross.com/1884.html"  # 替换为目标网站URL
    target_field = "本次节点订阅地址："                # 替换为实际要匹配的字段
    extract_and_copy_url(target_website, target_field)
