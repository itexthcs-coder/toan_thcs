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

def bt_dang18_p4_b3_c9_hh8(self):
    # Dạng 18: Ứng dụng thực tế - Vận chuyển thanh sắt thẳng qua góc rẽ vuông góc của hành lang chữ L
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Hành lang 2 nhánh rộng a (m) và b (m). Tại góc rẽ, thanh sắt nghiêng góc sao cho chạm góc trong I
        # và 2 tường ngoài tại A, B. Cho trước khoảng cách từ chân tường góc ngoài đến điểm chạm A là x (m).
        # Khi đó: tam giác vuông thứ nhất có 2 cạnh góc vuông là a và x -> cạnh huyền IA = sqrt(a^2 + x^2)
        # Tam giác vuông thứ hai đồng dạng với tam giác thứ nhất: cạnh góc vuông tương ứng là b và y = (a*b)/x -> IB = sqrt(b^2 + y^2)
        # Tổng chiều dài thanh sắt AB = IA + IB.
        configs = [
            (1.5, 2.0, 2.0, 2.5, 1.5, 2.5, 5.0),
            (3.0, 4.0, 4.0, 5.0, 3.0, 5.0, 10.0),
            (1.2, 1.6, 1.6, 2.0, 1.2, 2.0, 4.0),
            (2.4, 3.2, 3.2, 4.0, 2.4, 4.0, 8.0),
            (1.5, 3.6, 2.0, 2.5, 2.7, 4.5, 7.0)
        ]
        # Giải thích config: (a, b, x, ia, y, ib, total_ab)
        # Kiểm tra config 1: a=1.5, b=2.0, x=2.0 => IA = sqrt(1.5^2 + 2.0^2) = 2.5. y = a*b/x = 3.0/2.0 = 1.5 => IB = sqrt(2.0^2 + 1.5^2) = 2.5. AB = 5.0!
        # Kiểm tra config 5: a=1.5, b=3.6, x=2.0 => IA = sqrt(2.25 + 4) = 2.5. y = 1.5*3.6/2.0 = 2.7 => IB = sqrt(3.6^2 + 2.7^2) = sqrt(12.96 + 7.29) = sqrt(20.25) = 4.5. AB = 7.0!
        a, b, x_val, ia, y_val, ib, total_ab = random.choice(configs)

        def fmt_vn(val):
            if val == int(val):
                return str(int(val))
            return str(val).replace('.', ',')

        a_s = fmt_vn(a)
        b_s = fmt_vn(b)
        x_s = fmt_vn(x_val)
        ia_s = fmt_vn(ia)
        y_s = fmt_vn(y_val)
        ib_s = fmt_vn(ib)
        ab_s = fmt_vn(total_ab)
        a2_s = fmt_vn(round(a**2, 4))
        x2_s = fmt_vn(round(x_val**2, 4))
        ia2_s = fmt_vn(round(ia**2, 4))
        b2_s = fmt_vn(round(b**2, 4))
        y2_s = fmt_vn(round(y_val**2, 4))
        ib2_s = fmt_vn(round(ib**2, 4))

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (I) at (1.5,2.0);\n'
            '\\coordinate (A) at (0,3.5);\n'
            '\\coordinate (B) at (3.5,0);\n'
            '\\coordinate (H) at (0,2.0);\n'
            '\\coordinate (K) at (1.5,0);\n'
            '\\draw[line width=1pt] (0,4.2)--(O)--(4.5,0);\n'
            '\\draw[line width=1pt] (1.5,4.2)--(I)--(4.5,2.0);\n'
            '\\draw[line width=1pt] (A)--(B);\n'
            '\\draw[line width=1pt, dashed] (H)--(I)--(K);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (I) circle (1pt) node[above right] {$I$};\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (H) circle (1pt) node[left] {$H$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Một hành lang trong tòa nhà có dạng hình chữ L (hai nhánh vuông góc với nhau), trong đó nhánh thứ nhất rộng $IH = %s\\text{ m}$ và nhánh thứ hai rộng $IK = %s\\text{ m}$ ($O$ là góc tường ngoài, $I$ là góc tường trong). Người ta đặt nằm ngang một thanh sắt thẳng $AB$ đi qua góc rẽ sao cho thanh sắt chạm vào góc trong $I$ và hai bức tường ngoài tại $A, B$ với khoảng cách $AH = %s\\text{ m}$.\\
a) Tính độ dài đoạn $IA$ của thanh sắt.\\
b) Chứng minh $\\triangle IHA \\backsim \\triangle BKI$, từ đó tính độ dài đoạn $KB$ và tổng chiều dài của thanh sắt $AB$.'''
            % (a_s, b_s, x_s)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $IH$ là bề rộng nhánh thứ nhất của hành lang nên $IH \\perp OA$ tại $H$, suy ra $\\triangle IHA$ vuông tại $H$.\\
Áp dụng định lí Pythagore cho tam giác $IHA$ vuông tại $H$, ta có:\\
$IA^2 = IH^2 + AH^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $IA = %s\\text{ m}$.
\\item Tứ giác $OHIK$ có $\\widehat{O} = \\widehat{H} = \\widehat{K} = 90^\\circ$ nên $OHIK$ là hình chữ nhật, do đó $IH // OK$ và $IK // OH$.\\
Xét hai tam giác vuông $\\triangle IHA$ ($\\widehat{IHA} = 90^\\circ$) và $\\triangle BKI$ ($\\widehat{BKI} = 90^\\circ$), ta có:\\
$\\widehat{HAI} = \\widehat{KIB}$ (hai góc đồng vị do $OA // IK$).\\
Suy ra $\\triangle IHA \\backsim \\triangle BKI$ (g.g), do đó:\\
$\\dfrac{IH}{BK} = \\dfrac{AH}{IK} \\Rightarrow BK = \\dfrac{IH \\cdot IK}{AH} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.\\
Áp dụng định lí Pythagore cho tam giác $BKI$ vuông tại $K$, ta có:\\
$IB^2 = IK^2 + BK^2 = %s^2 + %s^2 = %s + %s = %s$.\\
Suy ra $IB = %s\\text{ m}$.\\
Tổng chiều dài của thanh sắt $AB$ là:\\
$AB = IA + IB = %s + %s = %s\\text{ (m)}$.
\\end{enumEX}'''
            % (
                hinh_ve,
                a_s, x_s, a2_s, x2_s, ia2_s,
                ia_s,
                a_s, b_s, x_s, y_s,
                b_s, y_s, b2_s, y2_s, ib2_s,
                ib_s,
                ia_s, ib_s, ab_s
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
    print(bt_dang18_p4_b3_c9_hh8(None))
