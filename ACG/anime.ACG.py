#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
二次元风格H5页面生成器 - 完整版
包含：互动问答、神女劈观视频、五章内容
"""

import os
from datetime import datetime


def create_complete_h5_page(output_filename="complete_acg_h5.html"):
    """
    生成完整的二次元风格H5页面

    Args:
        output_filename: 输出文件名，默认为 complete_acg_h5.html
    """

    # 获取当前日期
    current_date = datetime.now().strftime("%Y年%m月%d日")

    # 完整的HTML内容
    html_content = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>次元突破 | ACG文化与中日产业全景</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;700;800&display=swap" rel="stylesheet">
    <style>
        /* 二次元风格基础样式 */
        :root {{
            --anime-pink: #ff6bcb;
            --anime-blue: #6bcaff;
            --anime-purple: #b066ff;
            --anime-yellow: #ffde59;
            --anime-green: #6bff8f;
            --bg-gradient: linear-gradient(135deg, #1a0b2e 0%, #2d1b69 50%, #4a2ca5 100%);
            --card-bg: rgba(255, 255, 255, 0.95);
            --text-dark: #2d1b4e;
            --text-light: #ffffff;
            --accent-shadow: 0 0 20px rgba(255, 107, 203, 0.5);
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'M PLUS Rounded 1c', 'Microsoft YaHei', sans-serif;
            background: var(--bg-gradient);
            color: var(--text-dark);
            line-height: 1.8;
            min-height: 200vh;
            overflow-x: hidden;
            position: relative;
        }}

        /* 互动问答区域样式 */
        .interactive-section {{
            max-width: 1000px;
            margin: 40px auto;
            padding: 0 20px;
        }}

        .qa-container {{
            background: rgba(255, 255, 255, 0.95);
            border-radius: 25px;
            padding: 50px 40px;
            margin-bottom: 40px;
            box-shadow: 0 15px 40px rgba(0,0,0,0.2);
            position: relative;
            overflow: hidden;
            border: 3px solid var(--anime-yellow);
            opacity: 0;
            transform: translateY(30px);
            animation: fadeInUp 1s ease forwards 0.5s;
        }}

        .question-area {{
            text-align: center;
            margin-bottom: 40px;
            padding: 30px;
            background: linear-gradient(135deg, rgba(255, 222, 89, 0.1) 0%, rgba(255, 222, 89, 0.05) 100%);
            border-radius: 20px;
            border: 2px dashed var(--anime-yellow);
        }}

        .question-character {{
            width: 180px;
            height: 180px;
            border-radius: 50%;
            overflow: hidden;
            margin: 0 auto 20px;
            border: 5px solid var(--anime-yellow);
            box-shadow: 0 10px 25px rgba(255, 222, 89, 0.3);
        }}

        .question-character img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
        }}

        .question-text {{
            font-size: 28px;
            font-weight: 800;
            color: var(--text-dark);
            margin-bottom: 15px;
            position: relative;
            display: inline-block;
        }}

        .question-text::after {{
            content: '';
            position: absolute;
            bottom: -5px;
            left: 50%;
            transform: translateX(-50%);
            width: 100px;
            height: 4px;
            background: linear-gradient(90deg, var(--anime-yellow), var(--anime-pink));
            border-radius: 2px;
        }}

        .question-subtext {{
            font-size: 18px;
            color: var(--text-dark);
            opacity: 0.8;
        }}

        .answer-area {{
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, rgba(107, 202, 255, 0.1) 0%, rgba(107, 202, 255, 0.05) 100%);
            border-radius: 20px;
            border: 2px dashed var(--anime-blue);
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }}

        .answer-area:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(107, 202, 255, 0.2);
        }}

        .answer-character {{
            width: 240px;
            height: 240px;
            border-radius: 50%;
            overflow: hidden;
            margin: 0 auto 20px;
            border: 5px solid var(--anime-blue);
            box-shadow: 0 10px 25px rgba(107, 202, 255, 0.3);
            position: relative;
        }}

        .answer-character img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
            object-position: 105% 60%;
            transform: scale(1.0);
            transform-origin: center center;
        }}

        .answer-prompt {{
            font-size: 24px;
            font-weight: 700;
            color: var(--anime-blue);
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
        }}

        .answer-prompt i {{
            animation: bounce 2s infinite;
        }}

        .answer-description {{
            font-size: 16px;
            color: var(--text-dark);
            opacity: 0.7;
        }}

        @keyframes fadeInUp {{
            from {{
                opacity: 0;
                transform: translateY(30px);
            }}
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}

        @keyframes bounce {{
            0%, 20%, 50%, 80%, 100% {{ transform: translateY(0); }}
            40% {{ transform: translateY(-10px); }}
            60% {{ transform: translateY(-5px); }}
        }}

        /* 神女劈观视频样式 */
        .shennv-video-container {{
            margin: 40px 0;
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
            position: relative;
            border: 3px solid var(--anime-yellow);
            background: rgba(0, 0, 0, 0.8);
        }}

        .shennv-video-title {{
            font-size: 24px;
            font-weight: 700;
            color: var(--anime-yellow);
            text-align: center;
            padding: 20px;
            background: linear-gradient(90deg, rgba(179, 57, 56, 0.8), rgba(214, 93, 55, 0.8));
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 15px;
        }}

        .shennv-video-title i {{
            font-size: 28px;
            animation: pulse 2s infinite;
        }}

        @keyframes pulse {{
            0%, 100% {{ opacity: 1; transform: scale(1); }}
            50% {{ opacity: 0.7; transform: scale(1.1); }}
        }}

        /* 视频包装器 */
        .video-wrapper {{
            position: relative;
            padding-bottom: 56.25%; /* 16:9比例 */
            height: 0;
            overflow: hidden;
        }}

        .video-wrapper video {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            object-fit: cover;
            outline: none;
        }}

        /* 视频控制条 */
        .video-controls {{
            background: rgba(0, 0, 0, 0.8);
            padding: 15px;
            display: flex;
            align-items: center;
            gap: 15px;
            justify-content: center;
        }}

        .video-btn {{
            background: var(--anime-yellow);
            color: #000;
            border: none;
            padding: 10px 20px;
            border-radius: 25px;
            cursor: pointer;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
            transition: all 0.3s ease;
        }}

        .video-btn:hover {{
            background: #ffcc00;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(255, 222, 89, 0.4);
        }}

        .video-time {{
            color: white;
            font-size: 14px;
            font-family: monospace;
        }}

        /* 视频描述 */
        .video-description {{
            padding: 20px;
            background: rgba(255, 255, 255, 0.05);
            color: rgba(255, 255, 255, 0.9);
            font-size: 16px;
            line-height: 1.6;
            border-top: 1px solid rgba(255, 222, 89, 0.2);
        }}

        /* 动漫风格装饰元素 */
        .anime-decoration {{
            position: fixed;
            z-index: -1;
            opacity: 0.1;
            pointer-events: none;
        }}

        .decoration-1 {{
            top: 10%;
            left: 5%;
            font-size: 120px;
            color: var(--anime-pink);
            animation: float 8s ease-in-out infinite;
        }}

        .decoration-2 {{
            top: 20%;
            right: 8%;
            font-size: 90px;
            color: var(--anime-blue);
            animation: float 10s ease-in-out infinite reverse;
        }}

        .decoration-3 {{
            bottom: 15%;
            left: 10%;
            font-size: 80px;
            color: var(--anime-purple);
            animation: float 12s ease-in-out infinite;
        }}

        @keyframes float {{
            0%, 100% {{ transform: translateY(0) rotate(0deg); }}
            50% {{ transform: translateY(-30px) rotate(5deg); }}
        }}

        /* 漫画网点背景 */
        .comic-dots {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: 
                radial-gradient(circle at 25% 25%, rgba(255,255,255,0.05) 2px, transparent 3px),
                radial-gradient(circle at 75% 75%, rgba(255,255,255,0.05) 2px, transparent 3px);
            background-size: 60px 60px;
            z-index: -2;
            opacity: 0.3;
        }}

        /* 头部区域 */
        .anime-header {{
            padding: 80px 20px 40px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }}

        .header-content {{
            max-width: 1000px;
            margin: 0 auto;
            position: relative;
            z-index: 2;
        }}

        .main-title {{
            font-size: 52px;
            font-weight: 800;
            color: var(--text-light);
            text-shadow: 0 0 30px var(--anime-pink),
                         0 0 60px var(--anime-purple),
                         3px 3px 0 rgba(0,0,0,0.3);
            margin-bottom: 20px;
            letter-spacing: 2px;
            position: relative;
            display: inline-block;
        }}

        .main-title::after {{
            content: '';
            position: absolute;
            bottom: -10px;
            left: 50%;
            transform: translateX(-50%);
            width: 200px;
            height: 5px;
            background: linear-gradient(90deg, transparent, var(--anime-yellow), transparent);
            border-radius: 3px;
        }}

        .subtitle {{
            font-size: 22px;
            color: rgba(255,255,255,0.9);
            margin-bottom: 30px;
            font-weight: 300;
            max-width: 700px;
            margin-left: auto;
            margin-right: auto;
        }}

        /* 角色展示区 */
        .character-showcase {{
            display: flex;
            justify-content: center;
            gap: 30px;
            margin: 40px auto;
            max-width: 1000px;
            flex-wrap: wrap;
        }}

        .character-card {{
            width: 280px;
            background: rgba(255,255,255,0.9);
            border-radius: 20px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            transform: perspective(1000px) rotateY(-5deg);
            transition: all 0.5s ease;
            position: relative;
        }}

        .character-card:nth-child(2) {{
            transform: perspective(1000px) rotateY(0deg);
        }}

        .character-card:nth-child(3) {{
            transform: perspective(1000px) rotateY(5deg);
        }}

        .character-card:hover {{
            transform: perspective(1000px) rotateY(0deg) translateY(-10px);
            box-shadow: var(--accent-shadow), 0 15px 40px rgba(0,0,0,0.4);
        }}

        .character-img {{
            width: 100%;
            height: 320px;
            object-fit: cover;
            display: block;
            transition: transform 0.5s ease;
        }}

        .character-card:hover .character-img {{
            transform: scale(1.05);
        }}

        .character-tag {{
            position: absolute;
            top: 15px;
            right: 15px;
            background: var(--anime-pink);
            color: white;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: bold;
            box-shadow: 0 3px 10px rgba(0,0,0,0.2);
            z-index: 10;
        }}

        /* 内容区域 */
        .content-container {{
            max-width: 1000px;
            margin: 0 auto 80px;
            padding: 0 20px;
        }}

        /* 章节卡片 */
        .chapter-card {{
            background: var(--card-bg);
            border-radius: 25px;
            padding: 50px 40px;
            margin-bottom: 60px;
            box-shadow: 0 15px 40px rgba(0,0,0,0.2);
            position: relative;
            overflow: hidden;
            opacity: 0;
            transform: translateY(50px);
            transition: all 1s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            border: 3px solid transparent;
            background-clip: padding-box;
        }}

        .chapter-card.visible {{
            opacity: 1;
            transform: translateY(0);
        }}

        .chapter-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 8px;
            background: linear-gradient(90deg, var(--anime-pink), var(--anime-blue), var(--anime-purple));
        }}

        .chapter-number {{
            font-size: 24px;
            font-weight: 800;
            color: var(--anime-purple);
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 10px;
        }}

        .chapter-number::before {{
            content: '✦';
            font-size: 30px;
        }}

        .chapter-title {{
            font-size: 36px;
            font-weight: 800;
            color: var(--text-dark);
            margin-bottom: 30px;
            position: relative;
            display: inline-block;
        }}

        .chapter-title::after {{
            content: '';
            position: absolute;
            bottom: -10px;
            left: 0;
            width: 100px;
            height: 5px;
            background: linear-gradient(90deg, var(--anime-blue), transparent);
            border-radius: 3px;
        }}

        /* 内容样式 */
        .content-text {{
            font-size: 18px;
            line-height: 1.9;
            margin-bottom: 25px;
            text-align: justify;
        }}

        .highlight {{
            background: linear-gradient(120deg, rgba(255,107,203,0.15) 0%, rgba(107,202,255,0.15) 100%);
            padding: 3px 8px;
            border-radius: 5px;
            font-weight: 700;
            color: var(--anime-purple);
        }}

        /* ACG定义卡片 */
        .acg-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 30px;
            margin: 40px 0;
        }}

        .acg-item {{
            background: white;
            border-radius: 20px;
            padding: 30px;
            text-align: center;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
            border-top: 8px solid;
            position: relative;
            overflow: hidden;
        }}

        .acg-item:hover {{
            transform: translateY(-10px);
            box-shadow: 0 20px 40px rgba(0,0,0,0.15);
        }}

        .acg-item::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(45deg, transparent 30%, rgba(255,255,255,0.3) 50%, transparent 70%);
            transform: translateX(-100%);
            transition: transform 0.6s;
        }}

        .acg-item:hover::before {{
            transform: translateX(100%);
        }}

        .acg-letter {{
            font-size: 70px;
            font-weight: 800;
            margin-bottom: 15px;
            line-height: 1;
        }}

        .acg-a {{ border-color: var(--anime-pink); }}
        .acg-a .acg-letter {{ color: var(--anime-pink); }}

        .acg-c {{ border-color: var(--anime-blue); }}
        .acg-c .acg-letter {{ color: var(--anime-blue); }}

        .acg-g {{ border-color: var(--anime-green); }}
        .acg-g .acg-letter {{ color: var(--anime-green); }}

        .acg-name {{
            font-size: 24px;
            font-weight: 700;
            margin-bottom: 10px;
        }}

        /* 时间轴 */
        .timeline-container {{
            position: relative;
            margin: 50px 0;
            padding-left: 50px;
        }}

        .timeline-container::before {{
            content: '';
            position: absolute;
            left: 25px;
            top: 0;
            bottom: 0;
            width: 6px;
            background: linear-gradient(to bottom, var(--anime-pink), var(--anime-blue), var(--anime-purple));
            border-radius: 3px;
        }}

        .timeline-item {{
            position: relative;
            margin-bottom: 50px;
            padding-left: 30px;
            opacity: 0;
            transform: translateX(-30px);
            transition: all 0.8s ease;
        }}

        .timeline-item.visible {{
            opacity: 1;
            transform: translateX(0);
        }}

        .timeline-item::before {{
            content: '';
            position: absolute;
            left: -15px;
            top: 5px;
            width: 30px;
            height: 30px;
            background: white;
            border-radius: 50%;
            border: 6px solid;
            box-shadow: 0 0 0 4px white;
        }}

        .timeline-phase {{
            font-size: 20px;
            font-weight: 700;
            color: var(--text-dark);
            margin-bottom: 10px;
            display: inline-block;
            padding: 8px 20px;
            border-radius: 25px;
            background: white;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}

        .phase-1::before {{ border-color: var(--anime-pink); }}
        .phase-2::before {{ border-color: var(--anime-blue); }}
        .phase-3::before {{ border-color: var(--anime-purple); }}
        .phase-4::before {{ border-color: var(--anime-green); }}
        .phase-5::before {{ border-color: var(--anime-yellow); }}

        /* 影响分析 */
        .impact-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 25px;
            margin: 40px 0;
        }}

        .impact-card {{
            background: white;
            border-radius: 20px;
            padding: 25px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }}

        .impact-card:hover {{
            transform: translateY(-8px);
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
        }}

        .impact-icon {{
            font-size: 40px;
            margin-bottom: 20px;
            color: var(--anime-purple);
        }}

        .impact-title {{
            font-size: 20px;
            font-weight: 700;
            margin-bottom: 15px;
            color: var(--text-dark);
        }}

        /* 原神专题 */
        .genshin-feature {{
            background: linear-gradient(135deg, rgba(26,11,46,0.9) 0%, rgba(45,27,105,0.9) 100%);
            border-radius: 25px;
            padding: 40px;
            margin: 50px 0;
            color: white;
            position: relative;
            overflow: hidden;
            border: 3px solid var(--anime-yellow);
        }}

        .genshin-feature::before {{
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,222,89,0.1) 0%, transparent 70%);
            animation: rotate 20s linear infinite;
        }}

        @keyframes rotate {{
            0% {{ transform: rotate(0deg); }}
            100% {{ transform: rotate(360deg); }}
        }}

        .genshin-title {{
            font-size: 32px;
            font-weight: 800;
            color: var(--anime-yellow);
            margin-bottom: 20px;
            text-shadow: 0 0 10px rgba(255,222,89,0.5);
            position: relative;
            z-index: 2;
        }}

        /* 中日关系影响 */
        .relationship-impact {{
            background: white;
            border-radius: 25px;
            padding: 40px;
            margin: 50px 0;
            border: 3px dashed var(--anime-pink);
            position: relative;
        }}

        .warning-icon {{
            position: absolute;
            top: -25px;
            right: 30px;
            width: 50px;
            height: 50px;
            background: var(--anime-pink);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 24px;
            box-shadow: 0 5px 15px rgba(255,107,203,0.3);
        }}

        /* 页脚 */
        .anime-footer {{
            text-align: center;
            padding: 60px 20px;
            color: rgba(255,255,255,0.8);
            position: relative;
            overflow: hidden;
        }}

        .footer-title {{
            font-size: 28px;
            font-weight: 800;
            color: white;
            margin-bottom: 20px;
            text-shadow: 0 0 20px var(--anime-blue);
        }}

        .footer-subtitle {{
            font-size: 16px;
            max-width: 600px;
            margin: 0 auto 30px;
        }}

        /* 返回顶部按钮 */
        .back-to-top {{
            position: fixed;
            bottom: 40px;
            right: 40px;
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, var(--anime-pink), var(--anime-purple));
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 24px;
            cursor: pointer;
            box-shadow: var(--accent-shadow);
            opacity: 0;
            visibility: hidden;
            transform: translateY(20px);
            transition: all 0.3s ease;
            z-index: 1000;
            border: 3px solid white;
        }}

        .back-to-top.visible {{
            opacity: 1;
            visibility: visible;
            transform: translateY(0);
        }}

        .back-to-top:hover {{
            transform: translateY(-5px) scale(1.1);
            box-shadow: 0 0 30px rgba(255,107,203,0.8);
        }}

        /* 响应式设计 */
        @media (max-width: 768px) {{
            .main-title {{
                font-size: 36px;
            }}

            .subtitle {{
                font-size: 18px;
            }}

            .character-showcase {{
                gap: 20px;
            }}

            .character-card {{
                width: 100%;
                max-width: 300px;
            }}

            .chapter-card {{
                padding: 30px 20px;
            }}

            .chapter-title {{
                font-size: 28px;
            }}

            .timeline-container {{
                padding-left: 30px;
            }}

            .timeline-container::before {{
                left: 15px;
            }}

            .back-to-top {{
                bottom: 20px;
                right: 20px;
                width: 50px;
                height: 50px;
            }}

            .question-text {{
                font-size: 22px;
            }}

            .question-character {{
                width: 140px;
                height: 140px;
            }}

            .answer-character {{
                width: 200px;
                height: 200px;
            }}

            .shennv-video-title {{
                font-size: 20px;
                padding: 15px;
            }}

            .video-btn {{
                padding: 8px 15px;
                font-size: 14px;
            }}
        }}
    </style>
</head>
<body>
    <!-- 装饰元素 -->
    <div class="comic-dots"></div>
    <div class="anime-decoration decoration-1">☆</div>
    <div class="anime-decoration decoration-2">★</div>
    <div class="anime-decoration decoration-3">✦</div>

    <!-- 头部 -->
    <header class="anime-header">
        <div class="header-content">
            <h1 class="main-title">次元突破</h1>
            <div class="subtitle">穿越屏幕的羁绊 · 探寻ACG文化的中日产业交响曲</div>
        </div>
    </header>

    <!-- 互动问答区域 -->
    <div class="interactive-section">
        <div class="qa-container">
            <!-- 问题区域 -->
            <div class="question-area">
                <div class="question-character">
                    <img src="touyama_kasumi_hand_up.jpg" alt="户山香橙举手提问" 
                         onerror="this.onerror=null; this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22180%22 height=%22180%22 viewBox=%220 0 180 180%22%3E%3Ccircle cx=%2290%22 cy=%2290%22 r=%2285%22 fill=%22%23ffde59%22/%3E%3Ctext x=%2290%22 y=%22100%22 font-family=%22Arial%22 font-size=%2224%22 text-anchor=%22middle%22 fill=%22%23fff%22%3E戸山かすみ%3C/text%3E%3C/svg%3E';">
                </div>
                <h2 class="question-text">什么是ACG？</h2>
                <p class="question-subtext">这个问题困扰着许多人，让我们一起探索答案...</p>
            </div>

            <!-- 答案引导区域 -->
            <div class="answer-area" id="answerGuide">
                <div class="answer-character">
                    <img src="paimon_explaining.gif" alt="派蒙讲解ACG" 
                         onerror="this.onerror=null; this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22240%22 height=%22240%22 viewBox=%220 0 240 240%22%3E%3Ccircle cx=%22120%22 cy=%22120%22 r=%22115%22 fill=%22%236bcaff%22/%3E%3Ctext x=%22120%22 y=%22130%22 font-family=%22Arial%22 font-size=%2228%22 text-anchor=%22middle%22 fill=%22%23fff%22%3Eパイモン%3C/text%3E%3C/svg%3E';">
                </div>
                <div class="answer-prompt">
                    <i class="fas fa-hand-point-down"></i>
                    点击这里，让派蒙告诉你！
                    <i class="fas fa-hand-point-down"></i>
                </div>
                <p class="answer-description">来自《原神》的小向导派蒙将为你揭开ACG的神秘面纱</p>
            </div>
        </div>
    </div>

    <!-- 角色展示 -->
    <div class="header-content">
        <div class="character-showcase">
            <div class="character-card">
                <div class="character-tag">《JOJO的奇妙冒险》</div>
                <img src="jojo_character.jpg" alt="波鲁纳雷夫与银色战车" class="character-img" 
                     onerror="this.onerror=null; this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22280%22 height=%22320%22 viewBox=%220 0 280 320%22%3E%3Crect width=%22280%22 height=%22320%22 fill=%22%23f0f0f0%22/%3E%3Ctext x=%22140%22 y=%22160%22 font-family=%22Arial%22 font-size=%2216%22 text-anchor=%22middle%22 fill=%22%23999%22%3EJOJO角色展示图%3C/text%3E%3C/svg%3E';">
            </div>

            <div class="character-card">
                <div class="character-tag">二次元歌姬</div>
                <img src="blue_hair_girl.jpg" alt="蓝发双马尾女孩" class="character-img"
                     onerror="this.onerror=null; this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22280%22 height=%22320%22 viewBox=%220 0 280 320%22%3E%3Crect width=%22280%22 height=%22320%22 fill=%22%23f0f0f0%22/%3E%3Ctext x=%22140%22 y=%22160%22 font-family=%22Arial%22 font-size=%2216%22 text-anchor=%22middle%22 fill=%22%23999%22%3E蓝发双马尾女孩%3C/text%3E%3C/svg%3E';">
            </div>

            <div class="character-card">
                <div class="character-tag">元气少女</div>
                <img src="orange_hair_girl.jpg" alt="橙色短发女孩" class="character-img"
                     onerror="this.onerror=null; this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22280%22 height=%22320%22 viewBox=%220 0 280 320%22%3E%3Crect width=%22280%22 height=%22320%22 fill=%22%23f0f0f0%22/%3E%3Ctext x=%22140%22 y=%22160%22 font-family=%22Arial%22 font-size=%2216%22 text-anchor=%22middle%22 fill=%22%23999%22%3E橙色短发女孩%3C/text%3E%3C/svg%3E';">
            </div>
        </div>
    </div>

    <!-- 主要内容 -->
    <div class="content-container">
        <!-- 第一章：什么是ACG -->
        <section class="chapter-card" id="what-is-acg">
            <div class="chapter-number">CHAPTER 01</div>
            <h2 class="chapter-title">解码次元：ACG的真正含义</h2>

            <p class="content-text">
                正如画面中<span class="highlight">波鲁纳雷夫与银色战车的羁绊</span>，ACG（Animation, Comics, Games）代表着动画、漫画、游戏三者之间密不可分的联系。这不仅是一种娱乐形式的简称，更是一个完整的<span class="highlight">虚拟文化生态系统</span>。
            </p>

            <div class="acg-grid">
                <div class="acg-item acg-a">
                    <div class="acg-letter">A</div>
                    <div class="acg-name">ANIME</div>
                    <p>从手绘赛璐珞到3DCG，动画是用<span class="highlight">动态画面讲述故事</span>的艺术。日本动画（Anime）以其独特的表现手法和深刻主题，影响了全球一代人的审美。</p>
                </div>

                <div class="acg-item acg-c">
                    <div class="acg-letter">C</div>
                    <div class="acg-name">COMICS</div>
                    <p>漫画是<span class="highlight">静态画面的叙事诗</span>。从日本漫画（Manga）的分镜艺术到网络条漫的创新形式，它用图像和文字的巧妙结合创造无限想象空间。</p>
                </div>

                <div class="acg-item acg-g">
                    <div class="acg-letter">G</div>
                    <div class="acg-name">GAMES</div>
                    <p>电子游戏让观众成为<span class="highlight">故事的参与者</span>。从像素风独立游戏到3A大作，游戏创造了交互式的沉浸体验，打破了创作者与受众的边界。</p>
                </div>
            </div>

            <p class="content-text">
                如今，ACG已扩展为<span class="highlight">ACGN</span>（加入Novel轻小说），形成了从内容创作到衍生开发、从线上社区到线下活动的完整产业链。它不仅是娱乐消费，更是<span class="highlight">年轻一代的身份认同和文化语言</span>。
            </p>
        </section>

        <!-- 第二章：发展阶段 -->
        <section class="chapter-card" id="development-stages">
            <div class="chapter-number">CHAPTER 02</div>
            <h2 class="chapter-title">进化轨迹：中国二次元文化四十年</h2>

            <p class="content-text">
                从<span class="highlight">虚拟歌姬的魔性甩葱舞</span>到如今全民参与的盛况，中国二次元文化走过了波澜壮阔的四十年。让我们沿着时间轴，回顾这段从引进到创新的旅程：
            </p>

            <div class="timeline-container">
                <div class="timeline-item phase-1">
                    <div class="timeline-phase">启蒙期（1980-1990年代）</div>
                    <p>《铁臂阿童木》《聪明的一休》《圣斗士星矢》等作品通过电视台引进，打开了中国青少年的动画视野。这一时期主要是<span class="highlight">单向输入</span>，几乎没有本土原创。</p>
                </div>

                <div class="timeline-item phase-2">
                    <div class="timeline-phase">成长期（1990-2000年代）</div>
                    <p>《龙珠》《美少女战士》《灌篮高手》引发全民追番热潮。VCD/DVD的普及让动画传播突破电视限制。<span class="highlight">《宝莲灯》（1999）</span>成为首部商业化国产动画电影。</p>
                </div>

                <div class="timeline-item phase-3">
                    <div class="timeline-phase">爆发期（2000-2010年代）</div>
                    <p>互联网让日本新番实现同步传播。B站（2009年成立）等垂直社区崛起。<span class="highlight">《喜羊羊与灰太狼》</span>开创国产TV动画新模式，手游市场开始萌芽。</p>
                </div>

                <div class="timeline-item phase-4">
                    <div class="timeline-phase">成熟期（2010-2020年代）</div>
                    <p>移动互联网催生手游爆发，《王者荣耀》月流水峰值超30亿。国漫崛起，《狐妖小红娘》《一人之下》获市场认可。<span class="highlight">B站纳斯达克上市</span>，产业资本化加速。</p>
                </div>

                <div class="timeline-item phase-5">
                    <div class="timeline-phase">引领期（2020年代至今）</div>
                    <p>《原神》全球成功证明中国ACG的创新能力。虚拟偶像、元宇宙、AI绘画等新技术重塑产业形态。<span class="highlight">文化自信</span>成为国创发展的核心驱动力。</p>
                </div>
            </div>
        </section>

        <!-- 第三章：经济影响 -->
        <section class="chapter-card" id="economic-impact">
            <div class="chapter-number">CHAPTER 03</div>
            <h2 class="chapter-title">产业觉醒：二次元经济的中国力量</h2>

            <p class="content-text">
                就像<span class="highlight">穗乃果呐喊“要让这里座无虚席”</span>，二次元文化正为中国经济注入鲜活能量。曾经的"小众爱好"已成长为不容忽视的产业力量：
            </p>

            <div class="impact-grid">
                <div class="impact-card">
                    <div class="impact-icon"><i class="fas fa-chart-line"></i></div>
                    <div class="impact-title">千亿市场规模</div>
                    <p>2022年中国ACG核心产业规模超<span class="highlight">3000亿元</span>，预计2025年将突破1.2万亿元，年均增长率达15%以上。</p>
                </div>

                <div class="impact-card">
                    <div class="impact-icon"><i class="fas fa-users"></i></div>
                    <div class="impact-title">就业新引擎</div>
                    <p>创造超过<span class="highlight">500万个就业岗位</span>，涵盖游戏研发、动画制作、衍生品设计、虚拟偶像运营等新兴职业。</p>
                </div>

                <div class="impact-card">
                    <div class="impact-icon"><i class="fas fa-city"></i></div>
                    <div class="impact-title">城市产业集群</div>
                    <p>上海（游戏研发）、杭州（动漫之都）、广州（游戏发行）、成都（独立游戏）形成<span class="highlight">差异化产业布局</span>，带动区域经济发展。</p>
                </div>

                <div class="impact-card">
                    <div class="impact-icon"><i class="fas fa-globe-asia"></i></div>
                    <div class="impact-title">文化出海先锋</div>
                    <p>2022年中国游戏海外收入<span class="highlight">173亿美元</span>，动漫内容海外收入83亿美元，成为文化软实力输出的重要载体。</p>
                </div>
            </div>

            <p class="content-text">
                更重要的是，ACG产业具备强大的<span class="highlight">跨界融合能力</span>：与旅游结合诞生主题乐园，与教育结合开发STEAM课程，与医疗结合用于心理治疗，与零售结合创造IP衍生品经济。它不仅是文化产业，更是<span class="highlight">数字经济的创新试验田</span>。
            </p>
        </section>

        <!-- 第四章：文化反向输出 -->
        <section class="chapter-card" id="reverse-export">
            <div class="chapter-number">CHAPTER 04</div>
            <h2 class="chapter-title">逆流而上：中国ACG的海外进击</h2>

            <div class="genshin-feature">
                <h3 class="genshin-title"><i class="fas fa-gamepad"></i> 《原神》现象：文化输出的新范式</h3>
                <p class="content-text" style="color: rgba(255,255,255,0.9);">
                    米哈游的《原神》不仅是一款游戏的成功，更是<span class="highlight">中国文化元素全球化表达</span>的里程碑。它在45个国家/地区畅销榜登顶，首年营收超20亿美元，实现了从"引进来"到"走出去"的战略转变。
                </p>

                <p class="content-text" style="color: rgba(255,255,255,0.9); margin-top: 20px;">
                    《原神》的成功秘诀在于：<br>
                    1. <span class="highlight">文化融合叙事</span>：将中国山水美学、戏曲元素（如云堇）与国际奇幻设定巧妙结合<br>
                    2. <span class="highlight">技术全球领先</span>：开放世界设计、多平台互通、持续内容更新<br>
                    3. <span class="highlight">社区全球化运营</span>：多语言支持、本地化活动、全球同人创作激励
                </p>
            </div>

            <!-- 神女劈观视频展示 -->
            <div class="shennv-video-container">
                <div class="shennv-video-title">
                    <i class="fas fa-music"></i>
                    神女劈观 · 戏曲与游戏的完美融合
                    <i class="fas fa-play-circle"></i>
                </div>

                <div class="video-wrapper">
                    <!-- 视频文件 -->
                    <video id="shennvVideo" poster="shennv_poster.jpg" preload="metadata">
                        <source src="shennv_piguan.mp4" type="video/mp4">
                        <source src="shennv_piguan.webm" type="video/webm">
                        您的浏览器不支持视频播放，请升级浏览器。
                    </video>
                </div>

                <div class="video-controls">
                    <button class="video-btn" onclick="togglePlay()" id="playBtn">
                        <i class="fas fa-play"></i>
                        播放
                    </button>
                    <button class="video-btn" onclick="restartVideo()">
                        <i class="fas fa-redo"></i>
                        重播
                    </button>
                    <button class="video-btn" onclick="toggleMute()" id="muteBtn">
                        <i class="fas fa-volume-up"></i>
                        音量
                    </button>
                    <span class="video-time" id="timeDisplay">00:00 / 00:00</span>
                </div>

                <div class="video-description">
                    <p><strong>《神女劈观》</strong>是《原神》2.4版本中云堇的角色演示PV，将中国传统戏曲与现代游戏技术完美结合。视频展示了：</p>
                    <ul style="margin-top: 10px; padding-left: 20px;">
                        <li>⚡ 京剧唱腔与现代编曲的融合创新</li>
                        <li>🎭 云堇角色的戏曲造型与动作设计</li>
                        <li>🌏 在YouTube上获得超过2000万播放量</li>
                        <li>🎵 引发全球玩家对中国戏曲文化的兴趣</li>
                    </ul>
                    <p style="margin-top: 15px; font-style: italic;">
                        "这不仅是游戏内容的更新，更是中国文化的一次惊艳亮相。"
                    </p>
                </div>
            </div>

            <p class="content-text">
                除《原神》外，<span class="highlight">《崩坏：星穹铁道》</span>、<span class="highlight">《明日方舟》</span>、动画<span class="highlight">《时光代理人》</span>（Netflix上线）、《灵笼》等作品也在海外市场取得显著成绩。中国ACG企业正在从<span class="highlight">技术学习者</span>转变为<span class="highlight">模式创新者</span>和<span class="highlight">文化传播者</span>。
            </p>

            <p class="content-text">
                这种反向输出不仅带来经济利益，更重要的是<span class="highlight">改变了全球受众对中国文化的认知</span>。当日本玩家在《原神》里欣赏璃月地区的中国建筑美学，当欧美观众在《时光代理人》中感受当代中国都市情感，一种更加立体、现代的中国形象得以传播。
            </p>
        </section>

        <!-- 第五章：中日关系影响 -->
        <section class="chapter-card" id="china-japan-relations">
            <div class="chapter-number">CHAPTER 05</div>
            <h2 class="chapter-title">羁绊与挑战：中日关系的产业涟漪</h2>

            <div class="relationship-impact">
                <div class="warning-icon"><i class="fas fa-exclamation-triangle"></i></div>
                <p class="content-text">
                    中日两国ACG产业形成了<span class="highlight">深度互嵌的共生关系</span>：中国拥有庞大的市场和资本，日本拥有成熟的创作体系和IP储备。但这种 interdependence（相互依赖）也使产业容易受到政治关系波动的影响。
                </p>

                <h3 style="color: var(--anime-pink); margin: 30px 0 20px;">如果中日关系恶化可能带来的影响：</h3>

                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 30px; margin: 30px 0;">
                    <div>
                        <h4 style="color: var(--anime-blue); margin-bottom: 15px;">🇨🇳 对中国产业的影响</h4>
                        <ul style="list-style-type: none;">
                            <li style="margin-bottom: 10px; padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 日本IP授权中断或受限
                            </li>
                            <li style="margin-bottom: 10px; padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 技术合作与人才交流受阻
                            </li>
                            <li style="margin-bottom: 10px; padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 日本市场准入难度增加
                            </li>
                            <li style="padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 短期内优质内容供给减少
                            </li>
                        </ul>
                    </div>

                    <div>
                        <h4 style="color: var(--anime-purple); margin-bottom: 15px;">🇯🇵 对日本产业的影响</h4>
                        <ul style="list-style-type: none;">
                            <li style="margin-bottom: 10px; padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 失去最大海外市场和投资来源
                            </li>
                            <li style="margin-bottom: 10px; padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 动画制作委员会资金链紧张
                            </li>
                            <li style="margin-bottom: 10px; padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 中国资本撤资导致的制作危机
                            </li>
                            <li style="padding-left: 20px; position: relative;">
                                <span style="position: absolute; left: 0;">•</span> 全球竞争力相对下降
                            </li>
                        </ul>
                    </div>
                </div>

                <p class="content-text">
                    然而，危机中也蕴藏机遇：压力可能加速中国<span class="highlight">原创内容崛起</span>和<span class="highlight">技术自主创新</span>，同时促使日本产业寻求多元化市场。历史证明，即使在政治寒流中，<span class="highlight">民间文化交流</span>往往能保持一定韧性，因为真正的创意永远渴望跨越边界的对话。
                </p>

                <p class="content-text" style="font-weight: 700; color: var(--anime-purple); margin-top: 25px; padding: 20px; background: rgba(176, 102, 255, 0.1); border-radius: 15px;">
                    <i class="fas fa-quote-left" style="margin-right: 10px;"></i>
                    文化的力量在于它能建立超越政治的连接。当中日创作者在同一个二次元世界里追寻美与感动时，他们已经在编织和平的另一种可能。
                </p>
            </div>
        </section>
    </div>

    <!-- 页脚 -->
    <footer class="anime-footer">
        <div class="footer-title">次元之旅尚未结束</div>
        <div class="footer-subtitle">
            从波鲁纳雷夫的战斗到普通女孩的日常，从日本秋叶原到上海CP漫展，二次元文化正在重新定义这个时代的青春叙事。无论屏幕内外，我们都在参与一场前所未有的文化创造。
        </div>
        <div style="margin-top: 30px; font-size: 14px; opacity: 0.6;">
            本页面展示的三位角色分别代表：经典日漫传承（JOJO）、虚拟歌姬的兴起（初音未来）、动漫偶像团体（Lovelive）
        </div>
        <div style="margin-top: 20px; font-size: 12px; opacity: 0.5;">
            © 2025 次元突破局 | 数据来源：行业报告、企业财报、文化研究 | 设计：李佳朋 | 生成日期：{current_date}
        </div>
    </footer>

    <!-- 返回顶部 -->
    <div class="back-to-top" id="backToTop">
        <i class="fas fa-chevron-up"></i>
    </div>

    <script>
        // 互动问答功能
        class InteractiveQA {{
            constructor() {{
                this.answerGuide = document.getElementById('answerGuide');
                this.firstChapter = document.getElementById('what-is-acg');
                this.init();
            }}

            init() {{
                // 为答案引导区域添加点击事件
                this.answerGuide.addEventListener('click', () => {{
                    this.scrollToFirstChapter();
                }});

                // 添加键盘快捷键
                this.addKeyboardShortcuts();
            }}

            scrollToFirstChapter() {{
                // 计算目标位置（考虑固定导航栏的高度）
                const headerHeight = document.querySelector('.anime-header').offsetHeight;
                const chapterPosition = this.firstChapter.getBoundingClientRect().top + window.pageYOffset - headerHeight - 20;

                // 平滑滚动到第一章
                window.scrollTo({{
                    top: chapterPosition,
                    behavior: 'smooth'
                }});

                // 滚动完成后高亮第一章
                setTimeout(() => {{
                    this.highlightFirstChapter();
                }}, 800);
            }}

            highlightFirstChapter() {{
                // 添加高亮效果
                this.firstChapter.style.boxShadow = '0 0 30px rgba(255, 222, 89, 0.5)';
                this.firstChapter.style.transition = 'box-shadow 0.5s ease';

                // 3秒后移除高亮效果
                setTimeout(() => {{
                    this.firstChapter.style.boxShadow = '';
                }}, 3000);
            }}

            addKeyboardShortcuts() {{
                // 添加键盘快捷键
                document.addEventListener('keydown', (e) => {{
                    // 按空格键或回车键触发问答
                    if ((e.key === ' ' || e.key === 'Enter') && 
                        document.activeElement !== document.body &&
                        !e.target.matches('input, textarea')) {{
                        e.preventDefault();
                        this.scrollToFirstChapter();
                    }}

                    // 按ESC键回到问答区域
                    if (e.key === 'Escape') {{
                        const qaContainer = document.querySelector('.qa-container');
                        const qaPosition = qaContainer.getBoundingClientRect().top + window.pageYOffset - 100;
                        window.scrollTo({{
                            top: qaPosition,
                            behavior: 'smooth'
                        }});
                    }}
                }});
            }}
        }}

        // 神女劈观视频控制功能
        class ShennvVideoController {{
            constructor() {{
                this.video = document.getElementById('shennvVideo');
                this.playBtn = document.getElementById('playBtn');
                this.muteBtn = document.getElementById('muteBtn');
                this.timeDisplay = document.getElementById('timeDisplay');

                this.init();
            }}

            init() {{
                if (!this.video) return;

                // 视频加载完成后更新时长
                this.video.addEventListener('loadedmetadata', () => {{
                    this.updateTimeDisplay();
                }});

                // 视频时间更新
                this.video.addEventListener('timeupdate', () => {{
                    this.updateTimeDisplay();
                }});

                // 视频播放状态变化
                this.video.addEventListener('play', () => {{
                    this.playBtn.innerHTML = '<i class="fas fa-pause"></i>暂停';
                }});

                this.video.addEventListener('pause', () => {{
                    this.playBtn.innerHTML = '<i class="fas fa-play"></i>播放';
                }});

                // 视频结束
                this.video.addEventListener('ended', () => {{
                    this.playBtn.innerHTML = '<i class="fas fa-play"></i>播放';
                }});

                // 初始化时间显示
                this.updateTimeDisplay();
            }}

            updateTimeDisplay() {{
                if (!this.video) return;

                const currentTime = this.formatTime(this.video.currentTime);
                const duration = this.formatTime(this.video.duration || 0);
                this.timeDisplay.textContent = `${{currentTime}} / ${{duration}}`;
            }}

            formatTime(seconds) {{
                const mins = Math.floor(seconds / 60);
                const secs = Math.floor(seconds % 60);
                return `${{mins.toString().padStart(2, '0')}}:${{secs.toString().padStart(2, '0')}}`;
            }}
        }}

        // 全局视频控制函数
        function togglePlay() {{
            const video = document.getElementById('shennvVideo');
            if (!video) return;

            if (video.paused) {{
                video.play();
            }} else {{
                video.pause();
            }}
        }}

        function restartVideo() {{
            const video = document.getElementById('shennvVideo');
            if (!video) return;

            video.currentTime = 0;
            video.play();
        }}

        function toggleMute() {{
            const video = document.getElementById('shennvVideo');
            const muteBtn = document.getElementById('muteBtn');
            if (!video) return;

            video.muted = !video.muted;
            if (video.muted) {{
                muteBtn.innerHTML = '<i class="fas fa-volume-mute"></i>静音';
            }} else {{
                muteBtn.innerHTML = '<i class="fas fa-volume-up"></i>音量';
            }}
        }}

        // 滚动动画控制器
        class AnimeScrollAnimator {{
            constructor() {{
                this.chapterCards = document.querySelectorAll('.chapter-card');
                this.timelineItems = document.querySelectorAll('.timeline-item');
                this.backToTopBtn = document.getElementById('backToTop');

                this.init();
            }}

            init() {{
                // 初始检查可见元素
                this.checkVisibility();

                // 监听滚动事件
                window.addEventListener('scroll', () => {{
                    this.checkVisibility();
                    this.toggleBackToTop();
                }});

                // 返回顶部功能
                this.backToTopBtn.addEventListener('click', () => {{
                    window.scrollTo({{ top: 0, behavior: 'smooth' }});
                }});

                // 初始显示第一个章节
                setTimeout(() => {{
                    if (this.chapterCards[0]) {{
                        this.chapterCards[0].classList.add('visible');
                    }}
                }}, 300);

                // 卡片悬停效果增强
                this.setupCardHover();
            }}

            checkVisibility() {{
                // 检查章节卡片
                this.chapterCards.forEach(card => {{
                    const rect = card.getBoundingClientRect();
                    const windowHeight = window.innerHeight;

                    if (rect.top <= windowHeight * 0.8 && rect.bottom >= 0) {{
                        card.classList.add('visible');
                    }}
                }});

                // 检查时间轴项目
                this.timelineItems.forEach(item => {{
                    const rect = item.getBoundingClientRect();
                    const windowHeight = window.innerHeight;

                    if (rect.top <= windowHeight * 0.85 && rect.bottom >= 0) {{
                        item.classList.add('visible');
                    }}
                }});
            }}

            toggleBackToTop() {{
                if (window.pageYOffset > 500) {{
                    this.backToTopBtn.classList.add('visible');
                }} else {{
                    this.backToTopBtn.classList.remove('visible');
                }}
            }}

            setupCardHover() {{
                // ACG卡片悬停效果
                const acgItems = document.querySelectorAll('.acg-item');
                acgItems.forEach(item => {{
                    item.addEventListener('mouseenter', function() {{
                        const colorMap = {{
                            'acg-a': '#ff6bcb',
                            'acg-c': '#6bcaff', 
                            'acg-g': '#6bff8f'
                        }};

                        const type = Array.from(this.classList).find(cls => cls.startsWith('acg-'));
                        if (type && colorMap[type]) {{
                            this.style.boxShadow = `0 15px 35px ${{colorMap[type]}}40`;
                        }}
                    }});

                    item.addEventListener('mouseleave', function() {{
                        this.style.boxShadow = '';
                    }});
                }});
            }}
        }}

        // 页面加载完成后初始化
        document.addEventListener('DOMContentLoaded', () => {{
            // 初始化互动问答
            const interactiveQA = new InteractiveQA();

            // 初始化视频控制器
            const videoController = new ShennvVideoController();

            // 初始化动画控制器
            const animator = new AnimeScrollAnimator();

            // 添加页面加载动画
            document.body.style.opacity = '0';
            setTimeout(() => {{
                document.body.style.transition = 'opacity 0.8s ease';
                document.body.style.opacity = '1';
            }}, 100);

            // 控制台彩蛋
            console.log('%c✨ 欢迎来到二次元空间！ ✨', 'color: #ff6bcb; font-size: 18px; font-weight: bold;');
            console.log('%cここが、新しいアニメの世界だ！', 'color: #6bcaff; font-size: 14px;');
            console.log('%c💡 提示：点击派蒙或按空格键开始探索ACG世界', 'color: #ffde59; font-size: 14px;');
            console.log('%c🎮 视频控制：空格键播放/暂停，M键静音，R键重播', 'color: #6bff8f; font-size: 14px;');

            // 添加键盘快捷键控制视频
            document.addEventListener('keydown', (e) => {{
                const video = document.getElementById('shennvVideo');
                if (!video) return;

                // 空格键切换播放/暂停（当焦点不在输入框时）
                if (e.key === ' ' && !e.target.matches('input, textarea')) {{
                    e.preventDefault();
                    togglePlay();
                }}

                // M键切换静音
                if (e.key.toLowerCase() === 'm') {{
                    toggleMute();
                }}

                // R键重播
                if (e.key.toLowerCase() === 'r') {{
                    restartVideo();
                }}
            }});
        }});

        // 窗口大小变化时重新计算
        window.addEventListener('resize', () => {{
            const animator = new AnimeScrollAnimator();
            animator.checkVisibility();
        }});
    </script>
</body>
</html>'''

    # 写入文件
    with open(output_filename, 'w', encoding='utf-8') as f:
        f.write(html_content)

    return output_filename


def main():
    """主函数"""
    print("=" * 60)
    print("🎮 二次元风格H5页面生成器 - 完整版")
    print("=" * 60)

    # 获取用户输入的文件名
    default_name = "complete_acg_h5.html"
    user_input = input(f"请输入输出文件名（默认为 {default_name}）: ").strip()

    if user_input:
        output_file = user_input if user_input.endswith('.html') else user_input + '.html'
    else:
        output_file = default_name

    try:
        # 生成H5页面
        generated_file = create_complete_h5_page(output_file)

        # 获取文件的绝对路径
        abs_path = os.path.abspath(generated_file)

        print(f"\n✅ H5页面已成功生成：{generated_file}")
        print(f"📂 文件位置：{abs_path}")
        print("\n🎯 完整功能列表：")
        print("   1. 互动问答：户山香橙提问，派蒙引导（已调整派蒙位置居中）")
        print("   2. 神女劈观视频：完整的视频播放器与控制功能")
        print("   3. 五章内容：全面的ACG文化分析")
        print("   4. 二次元视觉：完整的动漫风格设计")
        print("   5. 响应式设计：适配各种设备")
        print("\n📋 页面内容概览：")
        print("   ✦ 互动问答：户山香橙提问，派蒙引导")
        print("   ✦ CHAPTER 01: 解码次元 - ACG的真正含义")
        print("   ✦ CHAPTER 02: 进化轨迹 - 中国二次元文化四十年")
        print("   ✦ CHAPTER 03: 产业觉醒 - 二次元经济的中国力量")
        print("   ✦ CHAPTER 04: 逆流而上 - 中国ACG的海外进击（含神女劈观视频）")
        print("   ✦ CHAPTER 05: 羁绊与挑战 - 中日关系的产业涟漪")
        print("\n🖼️ 所需图片/视频文件：")
        print("   1. touyama_kasumi_hand_up.jpg - 户山香橙举手提问")
        print("   2. paimon_explaining.gif - 派蒙讲解GIF（已调整居中）")
        print("   3. jojo_character.jpg - JOJO角色图片")
        print("   4. blue_hair_girl.jpg - 蓝发双马尾女孩")
        print("   5. orange_hair_girl.jpg - 橙色短发女孩")
        print("   6. shennv_piguan.mp4 - 神女劈观视频（MP4格式）")
        print("   7. shennv_piguan.webm - 神女劈观视频（WebM格式，可选）")
        print("   8. shennv_poster.jpg - 视频封面图片（可选）")
        print("\n🎮 交互功能：")
        print("   • 点击派蒙区域跳转到第一章")
        print("   • 空格键：播放/暂停视频 & 跳转到第一章")
        print("   • M键：视频静音切换")
        print("   • R键：视频重播")
        print("   • ESC键：回到问答区域")
        print("\n🚀 使用方法：")
        print(f"   1. 双击 {generated_file} 在浏览器中打开")
        print("   2. 或使用Python启动HTTP服务器：")
        print("      python -m http.server 8000")
        print("      然后在浏览器中访问 http://localhost:8000")
        print("\n🔧 自定义修改提示：")
        print("   1. 派蒙位置已调整为 object-position: 48% 50%")
        print("   2. 如需进一步调整，修改CSS中 .answer-character img 的 object-position")
        print("   3. 所有图片路径可在HTML中搜索相应文件名进行修改")

    except Exception as e:
        print(f"\n❌ 生成H5页面时出错：{e}")
        print("请检查文件写入权限或磁盘空间。")


if __name__ == "__main__":
    main()