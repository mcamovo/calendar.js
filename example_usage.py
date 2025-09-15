#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书自动点击评论工具使用示例
"""

from xiaohongshu_auto_comment_advanced import XiaohongshuAutoCommentAdvanced

def example_basic_usage():
    """基本使用示例"""
    print("=== 基本使用示例 ===")
    
    # 创建自动点击实例
    auto_comment = XiaohongshuAutoCommentAdvanced()
    
    # 运行自动点击（使用默认配置）
    success = auto_comment.run()
    
    if success:
        print("✅ 自动点击任务完成")
    else:
        print("❌ 自动点击任务失败")

def example_custom_url():
    """自定义URL示例"""
    print("=== 自定义URL示例 ===")
    
    # 创建自动点击实例
    auto_comment = XiaohongshuAutoCommentAdvanced()
    
    # 指定目标URL
    target_url = "https://www.xiaohongshu.com/explore/your_note_id"
    
    # 运行自动点击
    success = auto_comment.run(target_url)
    
    if success:
        print("✅ 自定义URL自动点击任务完成")
    else:
        print("❌ 自定义URL自动点击任务失败")

def example_custom_config():
    """自定义配置示例"""
    print("=== 自定义配置示例 ===")
    
    # 创建自定义配置
    custom_config = {
        "wait_timeout": 20,
        "max_scrolls": 3,
        "click_delay_min": 2,
        "click_delay_max": 5,
        "headless_mode": True
    }
    
    # 保存自定义配置
    import json
    with open('custom_config.json', 'w', encoding='utf-8') as f:
        json.dump(custom_config, f, ensure_ascii=False, indent=2)
    
    # 使用自定义配置创建实例
    auto_comment = XiaohongshuAutoCommentAdvanced('custom_config.json')
    
    # 运行自动点击
    success = auto_comment.run()
    
    if success:
        print("✅ 自定义配置自动点击任务完成")
    else:
        print("❌ 自定义配置自动点击任务失败")

def main():
    """主函数"""
    print("小红书自动点击评论工具 - 使用示例")
    print("=" * 50)
    
    while True:
        print("\n请选择示例:")
        print("1. 基本使用示例")
        print("2. 自定义URL示例")
        print("3. 自定义配置示例")
        print("4. 退出")
        
        choice = input("请输入选择 (1-4): ").strip()
        
        if choice == '1':
            example_basic_usage()
        elif choice == '2':
            example_custom_url()
        elif choice == '3':
            example_custom_config()
        elif choice == '4':
            print("退出程序")
            break
        else:
            print("无效选择，请重新输入")

if __name__ == "__main__":
    main()