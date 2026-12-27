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

def bt_dang6_p4_b1_c5_hh6(self):
    # Dạng 6: Hoàn thiện hình đối xứng trên lưới ô vuông và chứng minh bất biến (TikZ)
    u = random.choice([1, 2, 3])
    s_o = u * u
    mau = random.choice(['m1', 'm2'])
    if mau == 'm1':
        cells = [(0.5, 0.5), (1.0, 0.5), (1.0, 1.0), (1.0, 1.5), (0.5, 1.5)]
        k = 5
        # Hang 1 (y=0.5): 2 o -> doi xung thanh 4 o; Hang 2 (y=1.0): 1 o -> thanh 2 o; Hang 3 (y=1.5): 2 o -> thanh 4 o
        # Chu vi hinh hoan chinh (hinh chu C nguoc ghep lai thanh chu I rong!):
        # Hang 1: [0.5, 2.5] (4 o), Hang 2: [1.0, 2.0] (2 o), Hang 3: [0.5, 2.5] (4 o)
        # Canh: tren 4u, duoi 4u, 2 dau tren/duoi 2*2u, 2 lom ngang 4*u, 2 dung giua 2*u -> 4+4+2+2+4+2 = 18u!
        # Hoac dem truc tiep: ngang tren/duoi + lom: 4 + 4 + 4 = 12? Khoan: y=0.5 day 4u; y=1.0 co 2 bac moi ben 1u -> tong 2u; y=1.5 lom vao 1u moi ben -> 2u; dinh y=2.0 dai 4u.
        # Tong canh ngang = 4 + (1+1) + (1+1) + 4 = 12u!
        # Tong canh dung: ngoai cung trai/phai moi ben (1u duoi + 1u tren) = 4u; canh dung ben trong giua = 2u -> tong 6u!
        # Vay chu vi = 12u + 6u = 18u!
        cv_don_vi = 18
        tong_o = 10
        giai_cv = 'Theo chiều ngang có đáy dưới $4$, bậc dưới $2$, bậc trên $2$ và cạnh trên $4$ (tổng $12$ cạnh ô); theo chiều thẳng đứng có $4$ đoạn ngoài dài $1$ và $2$ đoạn giữa dài $1$ (tổng $6$ cạnh ô). Chu vi hình hoàn chỉnh là $(12 + 6) \\cdot %s = %s\\text{ cm}$.' % (u, cv_don_vi * u)
    else:
        cells = [(0.5, 0.5), (1.0, 0.5), (1.0, 1.0), (1.0, 1.5)]
        k = 4
        # Hang 1: 4 o [0.5, 2.5]; Hang 2: 2 o [1.0, 2.0]; Hang 3: 2 o [1.0, 2.0] (hinh chu T nguoc!)
        # Ngang: day 4u, bac 2u, dinh 2u -> 8u. Dung: ngoai 2*1u, trong 2*2u -> 6u. Tong = 14u!
        cv_don_vi = 14
        tong_o = 8
        giai_cv = 'Theo chiều ngang có đáy dưới $4$, phần bậc ngang hai bên $2$ và cạnh đỉnh $2$ (tổng $8$ cạnh ô); theo chiều thẳng đứng có hai cạnh bên phần đế $2$ và hai cạnh thân đứng cao $2$ mỗi bên là $4$ (tổng $6$ cạnh ô). Chu vi hình hoàn chỉnh là $(8 + 6) \\cdot %s = %s\\text{ cm}$.' % (u, cv_don_vi * u)

    dt_tong = tong_o * s_o
    dt_nua = k * s_o
    cv_tong = cv_don_vi * u

    fills = ''.join([
        '\\fill[black!25] (%s,%s) rectangle (%s,%s);\n\\draw[line width=0.9pt] (%s,%s) rectangle (%s,%s);\n'
        % (x, y, x + 0.5, y + 0.5, x, y, x + 0.5, y + 0.5)
        for x, y in cells
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.5cm, black!30, very thin] (0,0) grid (3.0,2.5);\n'
        '%s'
        '\\draw[line width=1.1pt, dashed] (1.5,-0.25)--(1.5,2.75) node[above] {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (fills)
    )

    noidungcauhoi = (
        'Trên lưới ô vuông (mỗi ô vuông nhỏ có cạnh bằng $%s\\text{ cm}$) cho phần hình tô xám gồm $%s$ ô nằm hoàn toàn bên trái đường thẳng $d$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cần tô thêm ít nhất bao nhiêu ô vuông nhỏ bên phải $d$ để thu được hình $(H)$ nhận $d$ làm trục đối xứng? Mô tả vị trí các ô cần tô thêm theo từng hàng.\n'
        '\\item Tính diện tích của hình $(H)$ theo hai cách và tính chu vi đường viền ngoài của hình $(H)$.\n'
        '\\item Nếu ta bỏ đi đồng thời một ô bất kì ở bên trái $d$ và ô đối xứng tương ứng của nó ở bên phải $d$, hình còn lại có nhận đường thẳng $d$ làm trục đối xứng nữa không? Vì sao?\n'
        '\\end{enumEX}'
        % (u, k, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì cả $%s$ ô tô xám ban đầu đều nằm hoàn toàn bên trái $d$ nên cần tô thêm ít nhất $%s$ ô vuông nhỏ đối xứng ở bên phải $d$.\\\\\n'
        'Ở mỗi hàng có bao nhiêu ô bên trái và cách $d$ bao nhiêu cột thì ta tô số ô tương ứng ở bên phải và cách $d$ đúng bấy nhiêu cột (sao cho tổng số ô toàn hình là $%s$ ô).\n'
        '\\item \\textbf{Cách 1 (nhân đôi diện tích phần bên trái):} Diện tích mỗi ô vuông nhỏ là $%s \\cdot %s = %s\\text{ cm}^2$. Diện tích phần bên trái $d$ là $%s \\cdot %s = %s\\text{ cm}^2$, nên diện tích hình $(H)$ là $2 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Cách 2 (đếm tổng số ô của hình):} Tổng số ô của $(H)$ là $%s + %s = %s$ ô, nên diện tích bằng $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '\\textbf{Tính chu vi:} %s\n'
        '\\item Có. Bởi vì hai ô bị xóa đi nằm đối xứng nhau qua đường thẳng $d$, nên toàn bộ các cặp ô còn lại vẫn đối xứng từng đôi một qua $d$. Khi gấp theo $d$, các phần còn lại vẫn chồng khít lên nhau.\n'
        '\\end{enumEX}'
        % (k, k, tong_o, u, u, s_o, k, s_o, dt_nua, dt_nua, dt_tong, k, k, tong_o, tong_o, s_o, dt_tong, giai_cv)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
