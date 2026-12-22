# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang20_p4_b1_c4_hh6(self):
    a = random.choice([5, 6, 8, 10])
    dt_1 = 6 * a * a
    cv_1 = 14 * a
    # Tam bia lon hinh chu nhat kich thuoc (nx * 4a) x (ny * 3a) -> dat vao moi o 4a x 3a mot hinh chu thap
    nx = random.randint(2, 4)
    ny = random.randint(2, 3)
    X_cm = nx * 4 * a
    Y_cm = ny * 3 * a
    so_hop = nx * ny
    dt_bia_lon = X_cm * Y_cm
    dt_bo_di_1 = 12 * a * a - dt_1 # 6*a^2
    dt_bo_di_tong = so_hop * dt_bo_di_1
    gia_tam = random.choice([25, 30, 35, 40])
    so_tam = random.randint(3, 6)
    tong_hop = so_tam * so_hop
    tong_tien = so_tam * gia_tam

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, dashed] (0,-1) rectangle (4,2);\n'
        '\\draw[line width=1pt] (0,1)--(1,1)--(1,2)--(2,2)--(2,1)--(4,1)--(4,0)--(2,0)--(2,-1)--(1,-1)--(1,0)--(0,0)--cycle;\n'
        '\\draw[line width=1pt] (1,0)--(1,1) (2,0)--(2,1) (3,0)--(3,1) (1,1)--(2,1) (1,0)--(2,0);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một xưởng thủ công sản xuất các chiếc hộp quà có nắp bằng cách cắt từ các tờ giấy bìa hình chữ nhật theo mẫu hình chữ thập gồm $6$ hình vuông cạnh $%s\\text{ cm}$ đặt lọt trong khung chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ (như hình vẽ, phần nét đứt là phần giấy cắt bỏ trong mỗi khung). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích phần giấy để làm $1$ chiếc hộp (gồm $6$ hình vuông) và chu vi đường cắt xung quanh mẫu chữ thập.\n'
        '\\item Từ một tấm bìa lớn kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, xưởng chia thành các khung chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ xếp khít nhau. Hỏi một tấm bìa lớn cắt được tất cả bao nhiêu mẫu hộp và tổng diện tích phần giấy bìa thừa phải bỏ đi ở một tấm bìa lớn là bao nhiêu xăng-ti-mét vuông?\n'
        '\\item Biết xưởng mua $%s$ tấm bìa lớn như trên với giá $%s\\,000$ đồng mỗi tấm. Tính tổng số hộp làm được và tổng số tiền mua giấy bìa.\n'
        '\\end{enumEX}' % (a, 4 * a, 3 * a, tikz, X_cm, Y_cm, 4 * a, 3 * a, so_tam, gia_tam)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích $1$ ô vuông cạnh $%s\\text{ cm}$ là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$, nên diện tích giấy làm $1$ chiếc hộp là: $6 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Đường viền ngoài mẫu chữ thập gồm $14$ cạnh ô vuông nên chu vi đường cắt là: $14 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\item Theo chiều dài cắt được $%s : %s = %s$ hàng khung, theo chiều rộng cắt được $%s : %s = %s$ cột khung.\\\\\n'
        'Số mẫu hộp cắt được từ một tấm bìa lớn là: $%s \\cdot %s = %s$ (mẫu hộp).\\\\\n'
        'Diện tích tấm bìa lớn là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích $%s$ mẫu hộp cắt ra là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Tổng diện tích phần giấy bìa thừa phải bỏ đi trên một tấm bìa lớn là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Với $%s$ tấm bìa lớn, tổng số hộp làm được là: $%s \\cdot %s = %s$ (chiếc hộp).\\\\\n'
        'Tổng số tiền mua giấy bìa là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\n'
        '\\end{enumEX}' % (
            a, a, a, a * a, a * a, dt_1, a, cv_1,
            X_cm, 4 * a, nx, Y_cm, 3 * a, ny,
            nx, ny, so_hop,
            X_cm, Y_cm, dt_bia_lon,
            so_hop, so_hop, dt_1, so_hop * dt_1,
            dt_bia_lon, so_hop * dt_1, dt_bo_di_tong,
            so_tam, so_tam, so_hop, tong_hop,
            so_tam, gia_tam, tong_tien
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
