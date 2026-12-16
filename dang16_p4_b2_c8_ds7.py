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
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def bt_dang16_p4_b2_c8_ds7(self):
    # Dạng 16 (Ứng dụng thực tế): Tấm bìa hình tròn chia 6 hình quạt bằng nhau (vẽ TikZ theo Hình 8.3)
    pt = random.choice([100, 50, 200])
    p1, p2, p3 = pt, 2 * pt, 3 * pt
    m_check = random.choice([1, 2, 3, 4, 5, 6])
    tikz = ('\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt] (O) circle (2);\n'
            '\\foreach \\ang in {0,60,120,180,240,300} {\n'
            '  \\draw[line width=1pt] (O) -- (\\ang:2);\n'
            '}\n'
            '\\fill (O) circle (1.5pt) node[below left] {$O$};\n'
            '\\draw[line width=1.2pt, ->] (0,0) -- (25:1.6);\n'
            '\\coordinate (A) at (120:2);\n'
            '\\coordinate (B) at (0:2);\n'
            '\\coordinate (C) at (240:2);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\node at (90:1.3) {$1$};\n'
            '\\node at (30:1.3) {$2$};\n'
            '\\node at (330:1.3) {$3$};\n'
            '\\node at (270:1.3) {$4$};\n'
            '\\node at (210:1.3) {$5$};\n'
            '\\node at (150:1.3) {$6$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}')

    noidungcauhoi = ('Một tấm bìa cứng hình tròn tâm $O$ được chia làm $6$ hình quạt tròn bằng nhau ghi các số $1; 2; 3; 4; 5; 6$ như hình vẽ dưới đây, được gắn vào trục quay có mũi tên ở tâm:\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Khi quay tấm bìa một lần (bỏ qua trường hợp mũi tên chỉ vào vạch chia), tìm xác suất của các biến cố: $A$: "Mũi tên dừng ở hình quạt ghi số bé hơn $7$"; $B$: "Mũi tên dừng ở hình quạt ghi số $0$"; $C$: "Mũi tên dừng ở hình quạt ghi số $%s$".\n'
                     '\\item Biết rằng nếu mũi tên dừng ở ô số $1$ hoặc $2$ (hình quạt $OAB$) thì được $%s$ điểm; ở ô $3$ hoặc $4$ (hình quạt $OBC$) được $%s$ điểm; ở ô $5$ hoặc $6$ (hình quạt $OCA$) được $%s$ điểm. Ba biến cố nhận được $%s; %s; %s$ điểm có đồng khả năng không? Tìm xác suất của chúng.\n'
                     '\\end{enumEX}' % (tikz, m_check, p1, p2, p3, p1, p2, p3))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Tính xác suất:\\\\\n'
               '- $A$ là biến cố chắc chắn nên $P(A) = 1$.\\\\\n'
               '- $B$ là biến cố không thể nên $P(B) = 0$.\\\\\n'
               '- Vì $6$ hình quạt có diện tích bằng nhau nên $6$ biến cố dừng ở các ô $1; 2; 3; 4; 5; 6$ là đồng khả năng và luôn xảy ra duy nhất một ô. Do đó $P(C) = \\dfrac{1}{6}$.\n'
               '\\item Ba biến cố nhận $%s; %s; %s$ điểm lần lượt ứng với ba hình quạt lớn $OAB, OBC, OCA$ có diện tích bằng nhau (mỗi vùng bằng $\\dfrac{1}{3}$ hình tròn), nên chúng đồng khả năng và luôn xảy ra duy nhất một biến cố. Vậy xác suất nhận mỗi mức điểm đều bằng $\\dfrac{1}{3}$.\n'
               '\\end{enumEX}' % (p1, p2, p3))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
