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

def bt_dang16_p4_b3_c9_hh8(self):
    # Dạng 16: Ứng dụng thực tế - Chiếc thang dựa vào bức tường thẳng đứng bị trượt chân thang
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn chiều dài thang L là cạnh huyền chung của 2 bộ ba Pythagore khác nhau:
        # L = 13: (5, 12, 13) -> (12, 5, 13) => chân thang trượt thêm 12 - 5 = 7m, đầu thang tụt 12 - 5 = 7m
        # L = 25: (7, 24, 25) -> (15, 20, 25) => chân thang trượt thêm 15 - 7 = 8m, đầu thang tụt 24 - 20 = 4m
        # L = 25: (7, 24, 25) -> (20, 15, 25) => chân thang trượt thêm 20 - 7 = 13m, đầu thang tụt 24 - 15 = 9m
        # L = 25: (15, 20, 25) -> (24, 7, 25) => chân thang trượt thêm 24 - 15 = 9m, đầu thang tụt 20 - 7 = 13m
        # L = 65: (16, 63, 65) -> (33, 56, 65) hoặc L = 10: (6, 8, 10) -> (8, 6, 10)
        # L = 15: (9, 12, 15) -> (12, 9, 15)
        # L = 20: (12, 16, 20) -> (16, 12, 20)
        configs = [
            (13, 5, 12, 12, 5),
            (25, 7, 24, 15, 20),
            (25, 7, 24, 20, 15),
            (25, 15, 20, 24, 7),
            (10, 6, 8, 8, 6),
            (15, 9, 12, 12, 9),
            (20, 12, 16, 16, 12)
        ]
        L, b1, a1, b2, a2 = random.choice(configs)
        truot_ra = b2 - b1
        tut_xuong = a1 - a2

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (0,3.2);\n'
            '\\coordinate (B) at (1.5,0);\n'
            '\\coordinate (C) at (0,2.0);\n'
            '\\coordinate (D) at (2.9,0);\n'
            '\\draw[line width=1pt] (0,3.7)--(O)--(3.6,0);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt, dashed] (C)--(D);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[left] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một chiếc thang cứu hỏa dài $%s\\text{ m}$ được đặt dựa vào bức tường thẳng đứng của một tòa nhà (góc giữa tường và mặt đất là góc vuông). Ban đầu, chân thang cách chân tường $%s\\text{ m}$. Trong quá trình sử dụng, chân thang bị trượt ra xa chân tường thêm $%s\\text{ m}$ nữa.\\
a) Tính độ cao ban đầu của đầu thang so với mặt đất.\\
b) Hỏi đầu trên của chiếc thang đã bị tụt xuống dọc theo bức tường một đoạn dài bao nhiêu mét?'''
            % (L, b1, truot_ra)
        )

        loigiai = (
            '''%s
Gọi $O$ là chân tường, $AB$ là vị trí ban đầu của chiếc thang và $CD$ là vị trí của chiếc thang sau khi bị trượt ($AB = CD = %s\\text{ m}$, $\\widehat{AOB} = \\widehat{COD} = 90^\\circ$).
\\begin{enumEX}[a)]{1}
\\item Ban đầu chân thang cách chân tường $OB = %s\\text{ m}$.\\
Áp dụng định lí Pythagore cho tam giác $AOB$ vuông tại $O$, ta có:\\
$AB^2 = OA^2 + OB^2 \\Rightarrow OA^2 = AB^2 - OB^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Suy ra $OA = %s\\text{ m}$.\\
Vậy độ cao ban đầu của đầu thang so với mặt đất là $%s\\text{ m}$.
\\item Sau khi chân thang trượt ra xa thêm $%s\\text{ m}$, khoảng cách mới từ chân thang đến chân tường là:\\
$OD = OB + BD = %s + %s = %s\\text{ (m)}$.\\
Áp dụng định lí Pythagore cho tam giác $COD$ vuông tại $O$, ta có:\\
$CD^2 = OC^2 + OD^2 \\Rightarrow OC^2 = CD^2 - OD^2 = %s^2 - %s^2 = %s - %s = %s$.\\
Suy ra $OC = %s\\text{ m}$.\\
Độ dài đoạn đầu thang bị tụt xuống dọc theo bức tường là:\\
$AC = OA - OC = %s - %s = %s\\text{ (m)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                L,
                b1,
                L, b1, L**2, b1**2, a1**2,
                a1, a1,
                truot_ra,
                b1, truot_ra, b2,
                L, b2, L**2, b2**2, a2**2,
                a2,
                a1, a2, tut_xuong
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
    print(bt_dang16_p4_b3_c9_hh8(None))
