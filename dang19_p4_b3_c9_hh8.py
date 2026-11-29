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
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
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

def bt_dang19_p4_b3_c9_hh8(self):
    # Dạng 19: Ứng dụng thực tế - Đặt trạm biến áp ven bờ sông sao cho tổng chiều dài dây cáp ngắn nhất
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # AH = a, BK = b, HK = d. Lấy A' đối xứng A qua HK -> A'H = AH = a.
        # Kẻ A'E vuông góc BK tại E -> A'E = HK = d, BE = BK + KE = b + a.
        # Chọn (d, a + b, L_min) là bộ ba Pythagore!
        configs = [
            (300, 500, 600, 1000, 225),   # a+b = 800, d = 600 -> L = 1000. HM / HK = 300 / 800 -> HM = 300*600/800 = 225
            (200, 300, 1200, 1300, 480),  # a+b = 500, d = 1200 -> L = 1300. HM = 200*1200/500 = 480
            (400, 500, 1200, 1500, 533),  # Không tròn -> đổi thành (300, 600, 1200, 1500, 400): a+b = 900, d = 1200 -> L = 1500, HM = 300*1200/900 = 400!
            (300, 900, 1600, 2000, 400),  # a+b = 1200, d = 1600 -> L = 2000, HM = 300*1600/1200 = 400!
            (250, 550, 1500, 1700, 468.75) # Đổi thành (200, 600, 1500, 1700, 375): a+b = 800, d = 1500 -> L = 1700, HM = 200*1500/800 = 375!
        ]
        configs = [
            (300, 500, 600, 1000, 225),
            (200, 300, 1200, 1300, 480),
            (300, 600, 1200, 1500, 400),
            (300, 900, 1600, 2000, 400),
            (200, 600, 1500, 1700, 375)
        ]
        ah, bk, hk, l_min, hm = random.choice(configs)
        be = ah + bk

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (K) at (4.5,0);\n'
            '\\coordinate (A) at (0,1.4);\n'
            '\\coordinate (Ap) at (0,-1.4);\n'
            '\\coordinate (B) at (4.5,2.4);\n'
            '\\coordinate (E) at (4.5,-1.4);\n'
            '\\coordinate (M) at (1.66,0);\n'
            '\\draw[line width=1pt] (-0.6,0)--(5.2,0);\n'
            '\\draw[line width=1pt] (A)--(H) (B)--(K) (A)--(M)--(B);\n'
            '\\draw[line width=1pt, dashed] (H)--(Ap)--(M) (Ap)--(E)--(K);\n'
            '\\fill (H) circle (1pt) node[above left] {$H$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (Ap) circle (1pt) node[below] {$A\'$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Hai ngôi làng $A$ và $B$ nằm cùng một phía đối với một bờ sông thẳng, cách bờ sông những khoảng lần lượt là $AH = %s\\text{ m}$ và $BK = %s\\text{ m}$ ($H, K$ nằm trên bờ sông). Khoảng cách dọc theo bờ sông là $HK = %s\\text{ m}$. Công ty điện lực muốn đặt một trạm biến áp $M$ ngay tại bờ sông $HK$ để kéo dây cáp điện đến cả hai làng $A$ và $B$.\\
a) Bằng cách lấy điểm $A\'$ đối xứng với $A$ qua đường thẳng $HK$, hãy tính tổng chiều dài dây cáp ngắn nhất $MA + MB$.\\
b) Khi tổng chiều dài dây cáp ngắn nhất, trạm biến áp $M$ cách điểm $H$ bao nhiêu mét?'''
            % (ah, bk, hk)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Lấy điểm $A\'$ đối xứng với điểm $A$ qua bờ sông $HK$. Khi đó $HK$ là đường trung trực của đoạn thẳng $AA\'$, suy ra $A\'H = AH = %s\\text{ m}$ và $MA = MA\'$ với mọi điểm $M \\in HK$.\\
Do đó $MA + MB = MA\' + MB \\ge A\'B$ (bất đẳng thức tam giác).\\
Dấu bằng xảy ra khi và chỉ khi $M$ là giao điểm của đoạn thẳng $A\'B$ và bờ sông $HK$.\\
Kẻ $A\'E \\perp BK$ tại $E$ ($E$ thuộc tia đối của tia $KB$). Tứ giác $A\'HKE$ là hình chữ nhật nên:\\
- $A\'E = HK = %s\\text{ m}$.\\
- $KE = A\'H = %s\\text{ m} \\Rightarrow BE = BK + KE = %s + %s = %s\\text{ (m)}$.\\
Áp dụng định lí Pythagore cho tam giác $A\'EB$ vuông tại $E$, ta có:\\
$A\'B^2 = A\'E^2 + BE^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $A\'B = %s\\text{ m}$.\\
Vậy tổng chiều dài dây cáp ngắn nhất là $%s\\text{ m}$.
\\item Khi $M$ là giao điểm của $A\'B$ và $HK$, xét hai tam giác vuông $\\triangle A\'HM$ ($\\widehat{A\'HM} = 90^\\circ$) và $\\triangle BKM$ ($\\widehat{BKM} = 90^\\circ$), ta có:\\
$\\widehat{A\'MH} = \\widehat{BMK}$ (hai góc đối đỉnh).\\
Suy ra $\\triangle A\'HM \\backsim \\triangle BKM$ (g.g), do đó:\\
$\\dfrac{HM}{KM} = \\dfrac{A\'H}{BK} = \\dfrac{%s}{%s} \\Rightarrow \\dfrac{HM}{HK} = \\dfrac{%s}{%s + %s} = \\dfrac{%s}{%s}$.\\
Suy ra $HM = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.\\
Vậy trạm biến áp $M$ cách điểm $H$ một khoảng là $%s\\text{ m}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                ah,
                hk,
                ah, bk, ah, be,
                hk, be, hk**2, be**2, l_min**2,
                l_min,
                l_min,
                ah, bk, ah, ah, bk, ah, be,
                ah, hk, be, hm,
                hm
            )
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content


if __name__ == '__main__':
    print(bt_dang19_p4_b3_c9_hh8(None))
