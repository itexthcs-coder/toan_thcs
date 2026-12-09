# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang18_p4_b1_c6_ds7(self):
    # Dạng 18: Ứng dụng trong Công nghệ & Nhiếp ảnh (Tỉ lệ khung hình)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # 16:9 cắt về 4:3 giữ nguyên chiều cao (chia hết cho 9 và 3)
        k = random.choice([120, 180, 240, 300])
        cao = 9 * k
        rong_goc = 16 * k
        rong_moi = (4 * cao) // 3 # = 12 * k
        
        dt_goc = rong_goc * cao
        dt_moi = rong_moi * cao
        dt_cat = dt_goc - dt_moi
        ti_so_cat = frac(dt_cat, dt_goc) # = 1/4

        noidungcauhoi = ('''Một bức ảnh kỹ thuật số gốc có kích thước độ phân giải là $%s \\times %s\\text{ pixels}$ (tỉ lệ khung hình chuẩn $16 : 9$). Để đăng tải lên một nền tảng mạng xã hội yêu cầu khung hình chuẩn $4 : 3$, người thiết kế giữ nguyên chiều cao $%s\\text{ pixels}$ và cắt bớt đều hai bên chiều rộng của bức ảnh (như phần gạch chéo trong hình minh họa). Hỏi chiều rộng của bức ảnh sau khi cắt là bao nhiêu pixel và phần diện tích bị cắt bỏ chiếm tỉ số bao nhiêu so với bức ảnh ban đầu?\\*
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (B) at (6.4,0);
    \\coordinate (C) at (6.4,3.6);
    \\coordinate (D) at (0,3.6);
    \\coordinate (E) at (0.8,0);
    \\coordinate (F) at (5.6,0);
    \\coordinate (G) at (5.6,3.6);
    \\coordinate (H) at (0.8,3.6);
    \\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
    \\draw[line width=1pt, dashed] (E)--(H) (F)--(G);
    \\fill (A) circle (1pt) node[below left] {$A$};
    \\fill (B) circle (1pt) node[below right] {$B$};
    \\fill (C) circle (1pt) node[above right] {$C$};
    \\fill (D) circle (1pt) node[above left] {$D$};
    \\fill (E) circle (1pt) node[below] {$E$};
    \\fill (F) circle (1pt) node[below] {$F$};
    \\fill (G) circle (1pt) node[above] {$G$};
    \\fill (H) circle (1pt) node[above] {$H$};
\\end{tikzpicture}
\\end{center}'''
                         % (rong_goc, cao, cao))

        loigiai = ('''Gọi chiều rộng của bức ảnh sau khi cắt là $x$ ($\\text{pixels}$, $0 < x < %s$).\\*
Vì bức ảnh sau khi cắt giữ nguyên chiều cao $%s\\text{ pixels}$ và đạt tỉ lệ khung hình chuẩn $4 : 3$, ta lập được tỉ lệ thức:\\*
$$\\frac{x}{%s} = \\frac{4}{3}$$\\*
Áp dụng tính chất cơ bản của tỉ lệ thức, ta tìm được chiều rộng mới là:\\*
$x = \\frac{%s \\cdot 4}{3} = %s\\text{ (pixels)}$.\\*
Diện tích bức ảnh gốc ban đầu là: $S_{\\text{gốc}} = %s \\cdot %s = %s\\text{ (pixels}^2\\text{)}$.\\*
Diện tích phần ảnh bị cắt bỏ ở hai bên là: $S_{\\text{cắt}} = (%s - %s) \\cdot %s = %s \\cdot %s = %s\\text{ (pixels}^2\\text{)}$.\\*
Tỉ số giữa phần diện tích bị cắt bỏ và diện tích bức ảnh ban đầu là:\\*
$$\\frac{S_{\\text{cắt}}}{S_{\\text{gốc}}} = \\frac{%s}{%s} = \\frac{1}{4}$$\\*
Vậy chiều rộng của bức ảnh sau khi cắt là $%s\\text{ pixels}$ và phần diện tích bị cắt bỏ chiếm $\\frac{1}{4}$ diện tích bức ảnh ban đầu.'''
                   % (rong_goc,
                      cao,
                      cao,
                      cao, rong_moi,
                      rong_goc, cao, dt_goc,
                      rong_goc, rong_moi, cao, rong_goc - rong_moi, cao, dt_cat,
                      dt_cat, dt_goc,
                      rong_moi))

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
