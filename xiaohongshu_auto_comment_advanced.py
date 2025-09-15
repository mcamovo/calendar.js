#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书自动点击评论脚本 - 高级版本
支持更多功能和更好的错误处理
"""

import time
import random
import logging
import json
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

class XiaohongshuAutoCommentAdvanced:
    def __init__(self, config_file='config.json'):
        """初始化小红书自动评论类 - 高级版本"""
        self.driver = None
        self.wait = None
        self.config = self.load_config(config_file)
        self.setup_logging()
        self.stats = {
            'start_time': None,
            'end_time': None,
            'total_comments_found': 0,
            'total_comments_clicked': 0,
            'errors': []
        }
        
    def load_config(self, config_file):
        """加载配置文件"""
        default_config = {
            "url": "https://www.xiaohongshu.com",
            "wait_timeout": 15,
            "scroll_pause_time": 2,
            "click_delay_min": 1.5,
            "click_delay_max": 4,
            "max_scrolls": 8,
            "comment_selectors": [
                "//div[contains(@class, 'comment')]//button[contains(text(), '点赞')]",
                "//div[contains(@class, 'comment')]//span[contains(@class, 'like')]",
                "//div[contains(@class, 'comment-item')]//button",
                "//div[contains(@class, 'comment')]//div[contains(@class, 'action')]//button",
                "//div[contains(@class, 'interaction')]//button",
                "//div[contains(@class, 'like-btn')]",
                "//button[contains(@class, 'like')]",
                "//span[contains(@class, 'like-count')]",
                "//div[contains(@class, 'comment')]//div[contains(@class, 'like')]",
                "//div[contains(@class, 'comment')]//i[contains(@class, 'like')]"
            ],
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "headless_mode": False,
            "window_size": {
                "width": 1920,
                "height": 1080
            },
            "retry_attempts": 3,
            "screenshot_on_error": True,
            "save_screenshots": True
        }
        
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    default_config.update(config)
            except Exception as e:
                print(f"配置文件加载失败，使用默认配置: {e}")
        
        return default_config
    
    def setup_logging(self):
        """设置日志"""
        log_filename = f"xiaohongshu_auto_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_filename, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        self.logger.info("日志系统初始化完成")
    
    def setup_driver(self):
        """设置Chrome浏览器驱动 - 改进版本"""
        chrome_options = Options()
        
        # 基本设置
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument(f'--user-agent={self.config["user_agent"]}')
        
        # 窗口大小设置
        window_size = self.config.get('window_size', {})
        chrome_options.add_argument(f'--window-size={window_size.get("width", 1920)},{window_size.get("height", 1080)}')
        
        # 无头模式
        if self.config.get('headless_mode', False):
            chrome_options.add_argument('--headless')
        
        # 其他优化设置
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-extensions')
        chrome_options.add_argument('--disable-plugins')
        chrome_options.add_argument('--disable-images')  # 禁用图片加载以提高速度
        
        try:
            # 使用webdriver-manager自动管理ChromeDriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # 执行反检测脚本
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
            self.driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['zh-CN', 'zh', 'en']})")
            
            self.wait = WebDriverWait(self.driver, self.config['wait_timeout'])
            self.logger.info("浏览器驱动初始化成功")
            return True
            
        except Exception as e:
            self.logger.error(f"浏览器驱动初始化失败: {e}")
            return False
    
    def random_delay(self, min_delay=None, max_delay=None):
        """随机延迟 - 改进版本"""
        min_delay = min_delay or self.config['click_delay_min']
        max_delay = max_delay or self.config['click_delay_max']
        delay = random.uniform(min_delay, max_delay)
        self.logger.debug(f"随机延迟: {delay:.2f}秒")
        time.sleep(delay)
    
    def scroll_page(self, scrolls=None):
        """滚动页面加载更多内容 - 改进版本"""
        scrolls = scrolls or self.config['max_scrolls']
        self.logger.info(f"开始滚动页面，共{scrolls}次")
        
        for i in range(scrolls):
            try:
                # 获取当前页面高度
                last_height = self.driver.execute_script("return document.body.scrollHeight")
                
                # 滚动到页面底部
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                
                # 等待新内容加载
                time.sleep(self.config['scroll_pause_time'])
                
                # 检查是否有新内容加载
                new_height = self.driver.execute_script("return document.body.scrollHeight")
                if new_height == last_height:
                    self.logger.info(f"第{i+1}次滚动后无新内容，停止滚动")
                    break
                
                self.logger.info(f"完成第{i+1}次滚动，页面高度: {new_height}")
                
            except Exception as e:
                self.logger.error(f"滚动页面时出错: {e}")
                break
    
    def find_comments(self):
        """查找页面上的评论元素 - 改进版本"""
        comments = []
        
        self.logger.info("开始查找评论元素")
        
        for i, selector in enumerate(self.config['comment_selectors']):
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    self.logger.info(f"选择器{i+1}找到{len(elements)}个元素: {selector}")
                    comments.extend(elements)
                else:
                    self.logger.debug(f"选择器{i+1}未找到元素: {selector}")
            except Exception as e:
                self.logger.warning(f"选择器{i+1}查找失败: {selector}, 错误: {e}")
        
        # 去重并过滤
        unique_comments = []
        seen_elements = set()
        
        for comment in comments:
            try:
                element_id = id(comment)
                if element_id not in seen_elements:
                    # 检查元素是否可见和可交互
                    if comment.is_displayed() and comment.is_enabled():
                        unique_comments.append(comment)
                        seen_elements.add(element_id)
            except Exception as e:
                self.logger.warning(f"检查元素时出错: {e}")
        
        self.stats['total_comments_found'] = len(unique_comments)
        self.logger.info(f"总共找到{len(unique_comments)}个唯一且可交互的评论元素")
        return unique_comments
    
    def click_comment(self, comment_element, attempt=1):
        """点击单个评论 - 改进版本"""
        max_attempts = self.config.get('retry_attempts', 3)
        
        try:
            # 滚动到元素可见
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", comment_element)
            self.random_delay(0.5, 1)
            
            # 使用ActionChains进行更自然的点击
            actions = ActionChains(self.driver)
            actions.move_to_element(comment_element).pause(0.5).click().perform()
            
            self.logger.info(f"成功点击评论 (尝试{attempt}/{max_attempts})")
            return True
            
        except Exception as e:
            self.logger.error(f"点击评论失败 (尝试{attempt}/{max_attempts}): {e}")
            
            if attempt < max_attempts:
                self.logger.info(f"重试点击评论...")
                time.sleep(2)
                return self.click_comment(comment_element, attempt + 1)
            else:
                self.stats['errors'].append(f"点击评论失败: {e}")
                return False
    
    def take_screenshot(self, filename=None):
        """截图功能"""
        if not self.config.get('screenshot_on_error', True):
            return
        
        try:
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"screenshot_{timestamp}.png"
            
            screenshot_path = f"/workspace/screenshots/{filename}"
            os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
            
            self.driver.save_screenshot(screenshot_path)
            self.logger.info(f"截图已保存: {screenshot_path}")
            
        except Exception as e:
            self.logger.error(f"截图失败: {e}")
    
    def auto_click_comments(self):
        """自动点击所有找到的评论 - 改进版本"""
        self.logger.info("开始自动点击评论")
        
        try:
            # 滚动页面加载更多内容
            self.scroll_page()
            
            # 查找评论
            comments = self.find_comments()
            
            if not comments:
                self.logger.warning("未找到任何评论元素")
                self.take_screenshot("no_comments_found.png")
                return False
            
            success_count = 0
            total_count = len(comments)
            
            for i, comment in enumerate(comments):
                self.logger.info(f"正在处理第{i+1}/{total_count}个评论")
                
                try:
                    if self.click_comment(comment):
                        success_count += 1
                        self.stats['total_comments_clicked'] = success_count
                    
                    # 随机延迟，避免操作过快
                    self.random_delay()
                    
                except Exception as e:
                    self.logger.error(f"处理第{i+1}个评论时出错: {e}")
                    self.stats['errors'].append(f"处理评论{i+1}失败: {e}")
                    continue
            
            self.logger.info(f"评论点击完成，成功点击{success_count}/{total_count}个评论")
            return success_count > 0
            
        except Exception as e:
            self.logger.error(f"自动点击评论过程中出错: {e}")
            self.take_screenshot("error_during_clicking.png")
            return False
    
    def generate_report(self):
        """生成运行报告"""
        self.stats['end_time'] = datetime.now()
        duration = (self.stats['end_time'] - self.stats['start_time']).total_seconds()
        
        report = {
            'start_time': self.stats['start_time'].strftime('%Y-%m-%d %H:%M:%S'),
            'end_time': self.stats['end_time'].strftime('%Y-%m-%d %H:%M:%S'),
            'duration_seconds': duration,
            'total_comments_found': self.stats['total_comments_found'],
            'total_comments_clicked': self.stats['total_comments_clicked'],
            'success_rate': f"{(self.stats['total_comments_clicked']/max(self.stats['total_comments_found'], 1)*100):.1f}%",
            'errors': self.stats['errors']
        }
        
        # 保存报告到文件
        report_filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        self.logger.info(f"运行报告已保存: {report_filename}")
        return report
    
    def run(self, target_url=None):
        """运行自动点击程序 - 改进版本"""
        self.stats['start_time'] = datetime.now()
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
            
            # 生成报告
            report = self.generate_report()
            
            if success:
                self.logger.info("自动点击评论任务完成")
                self.logger.info(f"成功率: {report['success_rate']}")
            else:
                self.logger.warning("自动点击评论任务未成功执行")
            
            return success
            
        except Exception as e:
            self.logger.error(f"程序运行出错: {e}")
            self.take_screenshot("critical_error.png")
            return False
        
        finally:
            if self.driver:
                self.logger.info("关闭浏览器")
                self.driver.quit()

def main():
    """主函数"""
    print("小红书自动点击评论工具 - 高级版本")
    print("=" * 60)
    
    # 创建自动点击实例
    auto_comment = XiaohongshuAutoCommentAdvanced()
    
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