#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书自动点击评论脚本
使用Selenium自动化浏览器操作
"""

import time
import random
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import json
import os

class XiaohongshuAutoComment:
    def __init__(self, config_file='config.json'):
        """初始化小红书自动评论类"""
        self.driver = None
        self.wait = None
        self.config = self.load_config(config_file)
        self.setup_logging()
        
    def load_config(self, config_file):
        """加载配置文件"""
        default_config = {
            "url": "https://www.xiaohongshu.com",
            "wait_timeout": 10,
            "scroll_pause_time": 2,
            "click_delay_min": 1,
            "click_delay_max": 3,
            "max_scrolls": 5,
            "comment_selectors": [
                "//div[contains(@class, 'comment')]//button[contains(text(), '点赞')]",
                "//div[contains(@class, 'comment')]//span[contains(@class, 'like')]",
                "//div[contains(@class, 'comment-item')]//button",
                "//div[contains(@class, 'comment')]//div[contains(@class, 'action')]//button"
            ],
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # 合并默认配置和用户配置
                    default_config.update(config)
            except Exception as e:
                print(f"配置文件加载失败，使用默认配置: {e}")
        
        return default_config
    
    def setup_logging(self):
        """设置日志"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('xiaohongshu_auto.log', encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def setup_driver(self):
        """设置Chrome浏览器驱动"""
        chrome_options = Options()
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument(f'--user-agent={self.config["user_agent"]}')
        
        # 可选：无头模式（后台运行）
        # chrome_options.add_argument('--headless')
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.wait = WebDriverWait(self.driver, self.config['wait_timeout'])
            self.logger.info("浏览器驱动初始化成功")
            return True
        except Exception as e:
            self.logger.error(f"浏览器驱动初始化失败: {e}")
            return False
    
    def random_delay(self, min_delay=None, max_delay=None):
        """随机延迟"""
        min_delay = min_delay or self.config['click_delay_min']
        max_delay = max_delay or self.config['click_delay_max']
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)
    
    def scroll_page(self, scrolls=None):
        """滚动页面加载更多内容"""
        scrolls = scrolls or self.config['max_scrolls']
        self.logger.info(f"开始滚动页面，共{scrolls}次")
        
        for i in range(scrolls):
            # 滚动到页面底部
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            self.random_delay(1, 2)
            
            # 等待新内容加载
            time.sleep(self.config['scroll_pause_time'])
            self.logger.info(f"完成第{i+1}次滚动")
    
    def find_comments(self):
        """查找页面上的评论元素"""
        comments = []
        
        for selector in self.config['comment_selectors']:
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    comments.extend(elements)
                    self.logger.info(f"使用选择器找到{len(elements)}个评论元素: {selector}")
            except Exception as e:
                self.logger.warning(f"选择器查找失败: {selector}, 错误: {e}")
        
        # 去重
        unique_comments = []
        seen_elements = set()
        for comment in comments:
            element_id = id(comment)
            if element_id not in seen_elements:
                unique_comments.append(comment)
                seen_elements.add(element_id)
        
        self.logger.info(f"总共找到{len(unique_comments)}个唯一评论元素")
        return unique_comments
    
    def click_comment(self, comment_element):
        """点击单个评论"""
        try:
            # 滚动到元素可见
            self.driver.execute_script("arguments[0].scrollIntoView(true);", comment_element)
            self.random_delay(0.5, 1)
            
            # 检查元素是否可点击
            if comment_element.is_displayed() and comment_element.is_enabled():
                comment_element.click()
                self.logger.info("成功点击评论")
                return True
            else:
                self.logger.warning("评论元素不可点击")
                return False
                
        except Exception as e:
            self.logger.error(f"点击评论失败: {e}")
            return False
    
    def auto_click_comments(self):
        """自动点击所有找到的评论"""
        self.logger.info("开始自动点击评论")
        
        # 滚动页面加载更多内容
        self.scroll_page()
        
        # 查找评论
        comments = self.find_comments()
        
        if not comments:
            self.logger.warning("未找到任何评论元素")
            return False
        
        success_count = 0
        total_count = len(comments)
        
        for i, comment in enumerate(comments):
            self.logger.info(f"正在处理第{i+1}/{total_count}个评论")
            
            if self.click_comment(comment):
                success_count += 1
            
            # 随机延迟，避免操作过快
            self.random_delay()
        
        self.logger.info(f"评论点击完成，成功点击{success_count}/{total_count}个评论")
        return success_count > 0
    
    def run(self, target_url=None):
        """运行自动点击程序"""
        url = target_url or self.config['url']
        
        if not self.setup_driver():
            return False
        
        try:
            self.logger.info(f"正在访问: {url}")
            self.driver.get(url)
            
            # 等待页面加载
            time.sleep(3)
            
            # 执行自动点击
            success = self.auto_click_comments()
            
            if success:
                self.logger.info("自动点击评论任务完成")
            else:
                self.logger.warning("自动点击评论任务未成功执行")
            
            return success
            
        except Exception as e:
            self.logger.error(f"程序运行出错: {e}")
            return False
        
        finally:
            if self.driver:
                self.logger.info("关闭浏览器")
                self.driver.quit()

def main():
    """主函数"""
    print("小红书自动点击评论工具")
    print("=" * 50)
    
    # 创建自动点击实例
    auto_comment = XiaohongshuAutoComment()
    
    # 获取用户输入的目标URL
    target_url = input("请输入小红书页面URL（直接回车使用默认首页）: ").strip()
    if not target_url:
        target_url = None
    
    # 运行自动点击
    success = auto_comment.run(target_url)
    
    if success:
        print("任务执行成功！")
    else:
        print("任务执行失败，请检查日志文件获取详细信息。")

if __name__ == "__main__":
    main()