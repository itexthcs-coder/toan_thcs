# -*- coding: utf-8 -*-
"""
Created on Sun Dec 06 15:33:00 2026
@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac
from random import randint, choice, shuffle
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def bt_dang20_p4_b4_c3_hh7(self):
    # Dạng 20 (Thực tế): Thiết kế khung cửa sổ bán nguyệt và hai thanh giằng phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_xOy = random.choice([50, 60, 70, 80, 100, 110, 120])
        goc_yOz = 180 - goc_xOy
        goc_uOy = goc_xOy // 2
        goc_yOv = goc_yOz // 2
        
        tikz = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (2.5, 0.5);\n"
            "\\coordinate (x) at (0, 0.5);\n"
            "\\coordinate (z) at (5, 0.5);\n"
            "\\coordinate (y) at (1.5, 2.8);\n"
            "\\coordinate (u) at (0.6, 1.8);\n"
            "\\coordinate (v) at (4.1, 2.2);\n"
            "\\draw[line width=1pt] (z) arc (0:180:2.5);\n"
            "\\draw[line width=1pt] (x)--(z) node[right] {$z$};\n"
            "\\node[left] at (x) {$x$};\n"
            "\\draw[line width=1pt] (O)--(y) node[above left] {$y$};\n"
            "\\draw[line width=1pt] (O)--(u) node[above left] {$u$};\n"
            "\\draw[line width=1pt] (O)--(v) node[above right] {$v$};\n"
            "\\fill (O) circle (1pt) node[below] {$O$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Một nghệ nhân thiết kế một khung cửa sổ hình bán nguyệt có cạnh đáy thẳng $xz$ với tâm $O$ ($Ox$ và $Oz$ là hai tia đối nhau). Khung cửa được chia làm hai phần kề nhau bởi thanh sắt thẳng $Oy$ sao cho $\\widehat{xOy} = %s^\\circ$. Để tăng độ cứng cáp, nghệ nhân hàn thêm hai thanh sắt phụ $Ou$ và $Ov$ lần lượt nằm chính giữa hai góc $\\widehat{xOy}$ và $\\widehat{yOz}$ (đóng vai trò là tia phân giác của mỗi góc, như hình vẽ).\\\\
            a) Tính số đo các góc $\\widehat{uOy}$ và $\\widehat{yOv}$.\\\\
            b) Chứng minh rằng hai thanh sắt phụ $Ou$ và $Ov$ vuông góc với nhau.%s'''
            % (goc_xOy, tikz)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $Ox$ và $Oz$ là hai tia đối nhau nên $\\widehat{xOy}$ và $\\widehat{yOz}$ là hai góc kề bù.\\\\
            Do đó: $\\widehat{xOy} + \\widehat{yOz} = 180^\\circ \\Rightarrow \\widehat{yOz} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\
            - Vì $Ou$ là tia phân giác của $\\widehat{xOy}$ nên: $\\widehat{uOy} = \\dfrac{1}{2}\\widehat{xOy} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.\\\\
            - Vì $Ov$ là tia phân giác của $\\widehat{yOz}$ nên: $\\widehat{yOv} = \\dfrac{1}{2}\\widehat{yOz} = \\dfrac{1}{2} \\cdot %s^\\circ = %s^\\circ$.
            \\item Vì tia $Oy$ nằm giữa hai tia $Ou$ và $Ov$ nên:\\\\
            $\\widehat{uOv} = \\widehat{uOy} + \\widehat{yOv} = %s^\\circ + %s^\\circ = 90^\\circ$.\\\\
            Vậy hai thanh sắt phụ $Ou$ và $Ov$ vuông góc với nhau.
            \\end{enumEX}'''
            % (goc_xOy, goc_yOz, goc_xOy, goc_uOy, goc_yOz, goc_yOv, goc_uOy, goc_yOv)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

if __name__ == '__main__':
    print(bt_dang20_p4_b4_c3_hh7(None))
