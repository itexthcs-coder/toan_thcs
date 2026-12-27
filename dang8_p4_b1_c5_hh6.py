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

def bt_dang8_p4_b1_c5_hh6(self):
    # Dạng 8: Phân tích tính đối xứng, diện tích 2 cách và chu vi của đa giác chữ T / chữ H đối xứng (TikZ)
    hinh = random.choice(['chu_T', 'chu_H'])
    u = random.choice([2, 3, 4])

    if hinh == 'chu_T':
        # Chu T tren luoi: thanh ngang rong 6u, cao 2u; thanh dung rong 2u, cao 4u -> tong cao 6u, rong 6u
        w_ngang = 6 * u
        h_ngang = 2 * u
        w_dung = 2 * u
        h_dung = 4 * u
        h_tong = 6 * u
        dt = w_ngang * h_ngang + w_dung * h_dung
        dt_ngoai = w_ngang * h_tong
        dt_khuyet = 2 * (2 * u * h_dung)
        cv = 2 * (w_ngang + h_tong)
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\fill[black!15] (0,2)--(1,2)--(1,0)--(2,0)--(2,2)--(3,2)--(3,3)--(0,3)--cycle;\n'
            '\\draw[line width=1pt] (0,2)--(1,2)--(1,0)--(2,0)--(2,2)--(3,2)--(3,3)--(0,3)--cycle;\n'
            '\\draw[line width=0.8pt, dashed] (1.5,-0.3)--(1.5,3.3) node[above] {$d$};\n'
            '\\node[above left] at (1.45,3.0) {$%s\\text{ cm}$};\n'
            '\\node[right] at (3.0,2.5) {$%s\\text{ cm}$};\n'
            '\\node[below] at (1.5,0) {$%s\\text{ cm}$};\n'
            '\\node[left] at (1.0,1.0) {$%s\\text{ cm}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (w_ngang, h_ngang, w_dung, h_dung)
        )
        noidungcauhoi = (
            'Cho đa giác chữ $T$ có các cạnh vuông góc với nhau và kích thước cho trên hình vẽ ($%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$, $%s\\text{ cm}$). %s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Đa giác chữ $T$ có bao nhiêu trục đối xứng? Hãy chỉ rõ trục đối xứng đó và giải thích vì sao không có trục đối xứng nào khác.\n'
            '\\item Tính diện tích đa giác chữ $T$ theo hai cách khác nhau.\n'
            '\\item Tính chu vi đa giác chữ $T$ và giải thích vì sao chu vi đó bằng đúng chu vi của hình chữ nhật nhỏ nhất bao ngoài đa giác chữ $T$.\n'
            '\\end{enumEX}'
            % (w_ngang, h_ngang, w_dung, h_dung, tikz)
        )
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Đa giác chữ $T$ có đúng $1$ trục đối xứng là đường thẳng thẳng đứng $d$ đi qua chính giữa thanh ngang phía trên và thanh đứng phía dưới. Không có trục nằm ngang vì nửa trên rộng $%s\\text{ cm}$ còn nửa dưới chỉ là thân rộng $%s\\text{ cm}$.\n'
            '\\item \\textbf{Cách 1 (chia thành $2$ hình chữ nhật):}\\\\\n'
            'Diện tích thanh ngang là $%s \\cdot %s = %s\\text{ cm}^2$. Diện tích thân đứng là $%s \\cdot %s = %s\\text{ cm}^2$.\\\\\n'
            'Tổng diện tích chữ $T$ là: $%s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
            '\\textbf{Cách 2 (lấy hình chữ nhật bao ngoài trừ hai góc khuyết):}\\\\\n'
            'Hình chữ nhật bao ngoài có chiều rộng $%s\\text{ cm}$ và chiều cao $%s + %s = %s\\text{ cm}$, diện tích là $%s \\cdot %s = %s\\text{ cm}^2$.\\\\\n'
            'Mỗi góc khuyết hai bên có chiều rộng $\\dfrac{%s - %s}{2} = %s\\text{ cm}$ và chiều cao $%s\\text{ cm}$, nên tổng diện tích hai góc khuyết là $2 \\cdot (%s \\cdot %s) = %s\\text{ cm}^2$.\\\\\n'
            'Diện tích chữ $T$ là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
            '\\item Nếu đẩy hai đoạn ngang dưới của thanh ngang xuống đáy và đẩy hai đoạn đứng của thân ra hai cạnh bên, các đoạn thẳng khít lại thành đúng $4$ cạnh của hình chữ nhật bao ngoài kích thước $%s\\text{ cm} \\times %s\\text{ cm}$.\\\\\n'
            'Do đó chu vi đa giác chữ $T$ đúng bằng chu vi hình chữ nhật bao ngoài: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\n'
            '\\end{enumEX}'
            % (w_ngang, w_dung, w_ngang, h_ngang, w_ngang * h_ngang, w_dung, h_dung, w_dung * h_dung, w_ngang * h_ngang, w_dung * h_dung, dt, w_ngang, h_ngang, h_dung, h_tong, w_ngang, h_tong, dt_ngoai, w_ngang, w_dung, 2 * u, h_dung, 2 * u, h_dung, dt_khuyet, dt_ngoai, dt_khuyet, dt, w_ngang, h_tong, w_ngang, h_tong, cv)
        )
    else:
        # Chu H doi xung 2 truc: 2 cot dung rong u, cao 5u; thanh giua ngang rong 3u, cao u -> tong rong 5u, cao 5u
        # (chinh xac: rong 6u, cao 5u: 2 cot rong 2u -> 2+2+2=6u? chon cot rong u, thanh giua 2u -> rong 4u, cao 5u; hoac rong 5u, cao 4u de khong la hinh vuong!)
        # Chon hinh chu H: chieu cao H = 5u, tong rong W = 4u (hai cot dung rong u, o giua khoet rong 2u; thanh giua cao u)
        h_cot = 5 * u
        w_cot = u
        w_giua = 2 * u
        h_giua = u
        w_tong = 4 * u
        h_lom = 2 * u  # (5u - u)/2 = 2u
        dt = 2 * (w_cot * h_cot) + w_giua * h_giua
        dt_ngoai = w_tong * h_cot
        dt_khuyet = 2 * (w_giua * h_lom)
        cv = 2 * (w_tong + h_cot) + 4 * h_lom
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\fill[black!15] (0,0)--(0.8,0)--(0.8,1.6)--(2.4,1.6)--(2.4,0)--(3.2,0)--(3.2,4.0)--(2.4,4.0)--(2.4,2.4)--(0.8,2.4)--(0.8,4.0)--(0,4.0)--cycle;\n'
            '\\draw[line width=1pt] (0,0)--(0.8,0)--(0.8,1.6)--(2.4,1.6)--(2.4,0)--(3.2,0)--(3.2,4.0)--(2.4,4.0)--(2.4,2.4)--(0.8,2.4)--(0.8,4.0)--(0,4.0)--cycle;\n'
            '\\draw[line width=0.8pt, dashed] (1.6,-0.3)--(1.6,4.3) node[above] {$d_1$};\n'
            '\\draw[line width=0.8pt, dashed] (-0.3,2.0)--(3.5,2.0) node[right] {$d_2$};\n'
            '\\node[left] at (0,2.0) {$%s\\text{ cm}$};\n'
            '\\node[above] at (0.4,4.0) {$%s\\text{ cm}$};\n'
            '\\node[below] at (1.6,1.6) {$%s\\text{ cm}$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (h_cot, w_cot, w_giua)
        )
        noidungcauhoi = (
            'Cho hình chữ $H$ có các góc đều là góc vuông với tổng chiều cao $%s\\text{ cm}$, bề rộng mỗi cột đứng là $%s\\text{ cm}$, khoảng rộng thanh ngang ở giữa là $%s\\text{ cm}$ và phần khuyết trên và dưới đối xứng cao $%s\\text{ cm}$ (cao thanh ngang ở giữa là $%s\\text{ cm}$, như hình vẽ). %s\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xác định các trục đối xứng của hình chữ $H$ trên và giải thích vì sao đường chéo nối hai đỉnh đối diện của hình chữ nhật bao ngoài không phải là trục đối xứng.\n'
            '\\item Tính diện tích hình chữ $H$ theo hai cách khác nhau.\n'
            '\\item Tính chu vi đường viền ngoài của hình chữ $H$.\n'
            '\\end{enumEX}'
            % (h_cot, w_cot, w_giua, h_lom, h_giua, tikz)
        )
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Hình chữ $H$ có đúng $2$ trục đối xứng là đường thẳng đứng $d_1$ đi qua chính giữa thanh ngang và đường thẳng ngang $d_2$ chia đôi chiều cao của hai cột đứng. Đường chéo hình chữ nhật bao ngoài ($%s\\text{ cm} \\times %s\\text{ cm}$) không phải trục đối xứng vì $%s \\neq %s$ và hai phần khuyết chỉ đối xứng theo phương đứng/ngang.\n'
            '\\item \\textbf{Cách 1 (chia thành $2$ cột đứng và $1$ thanh ngang giữa):}\\\\\n'
            'Diện tích hai cột đứng là $2 \\cdot (%s \\cdot %s) = %s\\text{ cm}^2$. Diện tích thanh ngang giữa là $%s \\cdot %s = %s\\text{ cm}^2$.\\\\\n'
            'Tổng diện tích hình chữ $H$ là: $%s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
            '\\textbf{Cách 2 (hình chữ nhật bao ngoài trừ hai phần khuyết trên và dưới):}\\\\\n'
            'Tổng bề rộng hình là $%s + %s + %s = %s\\text{ cm}$. Diện tích hình bao ngoài là $%s \\cdot %s = %s\\text{ cm}^2$.\\\\\n'
            'Diện tích hai phần khuyết trên và dưới là $2 \\cdot (%s \\cdot %s) = %s\\text{ cm}^2$.\\\\\n'
            'Diện tích hình chữ $H$ là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\n'
            '\\item Đẩy hai cạnh ngang của phần khuyết trên và khuyết dưới lên biên trên và biên dưới, ta được chu vi hình chữ nhật bao ngoài là $2 \\cdot (%s + %s) = %s\\text{ cm}$, cộng thêm $4$ cạnh đứng bên trong của hai phần khuyết (mỗi cạnh dài $%s\\text{ cm}$) là $4 \\cdot %s = %s\\text{ cm}$.\\\\\n'
            'Vậy chu vi hình chữ $H$ là: $%s + %s = %s\\text{ (cm)}$.\n'
            '\\end{enumEX}'
            % (w_tong, h_cot, w_tong, h_cot, w_cot, h_cot, 2 * w_cot * h_cot, w_giua, h_giua, w_giua * h_giua, 2 * w_cot * h_cot, w_giua * h_giua, dt, w_cot, w_giua, w_cot, w_tong, w_tong, h_cot, dt_ngoai, w_giua, h_lom, dt_khuyet, dt_ngoai, dt_khuyet, dt, w_tong, h_cot, 2 * (w_tong + h_cot), h_lom, h_lom, 4 * h_lom, 2 * (w_tong + h_cot), 4 * h_lom, cv)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
