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

def bt_dang15_p4_b3_c9_hh8(self):
    # Dạng 15: Đường xoắn ốc Pythagore - Tính độ dài cạnh huyền thứ n và tìm số tam giác cần dựng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Tam giác thứ 1: OA1A2 vuông tại A1 với OA1 = A1A2 = 1 => OA2 = sqrt(2)
        # Tam giác thứ n: OA_n A_{n+1} vuông tại A_n với A_n A_{n+1} = 1 => OA_{n+1} = sqrt(n + 1)
        n_step = random.choice([7, 8, 10, 11, 13, 14, 17, 19])
        # n_step là số tam giác vuông được vẽ -> cạnh huyền cuối là sqrt(n_step + 1)
        hyp_sq = n_step + 1
        hyp_dec = str(Decimal(str(math.sqrt(hyp_sq))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
        target_len = random.choice([4, 5, 6])
        needed_triangles = target_len**2 - 1

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A1) at (1.5,0);\n'
            '\\coordinate (A2) at (1.5,1.5);\n'
            '\\coordinate (A3) at (0.44,2.56);\n'
            '\\coordinate (A4) at (-0.86,1.81);\n'
            '\\draw[line width=1pt] (O)--(A1)--(A2)--cycle (O)--(A3)--(A2) (O)--(A4)--(A3);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A1) circle (1pt) node[below right] {$A_1$};\n'
            '\\fill (A2) circle (1pt) node[above right] {$A_2$};\n'
            '\\fill (A3) circle (1pt) node[above] {$A_3$};\n'
            '\\fill (A4) circle (1pt) node[left] {$A_4$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Bắt đầu từ tam giác vuông cân $OA_1A_2$ vuông tại $A_1$ với $OA_1 = A_1A_2 = 1\\text{ cm}$. Tiếp tục vẽ tam giác $OA_2A_3$ vuông tại $A_2$ với $A_2A_3 = 1\\text{ cm}$, tam giác $OA_3A_4$ vuông tại $A_3$ với $A_3A_4 = 1\\text{ cm}$, và cứ tiếp tục quy luật như vậy tạo thành một đường xoắn ốc Pythagore.\\
a) Tính độ dài cạnh huyền của tam giác vuông thứ $%s$ (tức là đoạn thẳng $OA_{%s}$, làm tròn kết quả đến chữ số thập phân thứ hai).\\
b) Hỏi cần vẽ liên tiếp bao nhiêu tam giác vuông theo quy luật trên để cạnh huyền của tam giác vuông cuối cùng có độ dài bằng đúng $%s\\text{ cm}$?'''
            % (n_step, n_step + 1, target_len)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Áp dụng định lí Pythagore cho các tam giác vuông liên tiếp:\\
- Trong $\\triangle OA_1A_2$ vuông tại $A_1$: $OA_2^2 = OA_1^2 + A_1A_2^2 = 1^2 + 1^2 = 2 \\Rightarrow OA_2 = \\sqrt{2}\\text{ (cm)}$.\\
- Trong $\\triangle OA_2A_3$ vuông tại $A_2$: $OA_3^2 = OA_2^2 + A_2A_3^2 = 2 + 1^2 = 3 \\Rightarrow OA_3 = \\sqrt{3}\\text{ (cm)}$.\\
- Trong $\\triangle OA_3A_4$ vuông tại $A_3$: $OA_4^2 = OA_3^2 + A_3A_4^2 = 3 + 1^2 = 4 \\Rightarrow OA_4 = \\sqrt{4}\\text{ (cm)}$.\\
Bằng quy nạp, sau khi vẽ đến tam giác vuông thứ $n$ ($\\triangle OA_nA_{n+1}$ vuông tại $A_n$), ta luôn có:\\
$OA_{n+1}^2 = n + 1 \\Rightarrow OA_{n+1} = \\sqrt{n + 1}\\text{ (cm)}$.\\
Với $n = %s$, độ dài cạnh huyền $OA_{%s}$ là:\\
$OA_{%s} = \\sqrt{%s + 1} = \\sqrt{%s} \\approx %s\\text{ (cm)}$.
\\item Để cạnh huyền của tam giác vuông thứ $n$ có độ dài bằng đúng $%s\\text{ cm}$, ta cần có:\\
$OA_{n+1} = %s \\Leftrightarrow \\sqrt{n + 1} = %s \\Leftrightarrow n + 1 = %s^2 = %s \\Leftrightarrow n = %s - 1 = %s$.\\
Vậy cần vẽ liên tiếp $%s$ tam giác vuông theo quy luật trên.
\\end{enumEX}'''
            % (
                hinh_ve,
                n_step, n_step + 1,
                n_step + 1, n_step, hyp_sq, hyp_dec,
                target_len,
                target_len, target_len, target_len, target_len**2, target_len**2, needed_triangles,
                needed_triangles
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
    print(bt_dang15_p4_b3_c9_hh8(None))
