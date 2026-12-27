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

def bt_dang15_p4_b2_c5_hh6(self):
    # Dạng 15: So sánh tính đối xứng tâm, đối xứng trục, chu vi và diện tích của 3 hình ghép ô vuông (TikZ)
    k = random.choice([2, 3, 4, 5])
    # H1: chu Z (4 o -> S = 4k^2, P = 10k)
    # H2: chu T (4 o -> S = 4k^2, P = 10k)
    # H3: dau cong (5 o -> S = 5k^2, P = 12k)
    s1 = 4 * k * k
    p1 = 10 * k
    s3 = 5 * k * k
    p3 = 12 * k

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\begin{scope}[shift={(-4.8,0)}]\n'
        '\\foreach \\x/\\y in {-1/1, 0/1, 0/0, 1/0}{\\fill[black!22] (\\x,\\y) rectangle (\\x+1,\\y+1); \\draw[line width=0.9pt] (\\x,\\y) rectangle (\\x+1,\\y+1);}\n'
        '\\node at (0.5,-0.55) {Hình $(1)$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(0,0)}]\n'
        '\\foreach \\x/\\y in {-1/1, 0/1, 1/1, 0/0}{\\fill[black!22] (\\x,\\y) rectangle (\\x+1,\\y+1); \\draw[line width=0.9pt] (\\x,\\y) rectangle (\\x+1,\\y+1);}\n'
        '\\node at (0.5,-0.55) {Hình $(2)$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(4.8,0)}]\n'
        '\\foreach \\x/\\y in {0/2, -1/1, 0/1, 1/1, 0/0}{\\fill[black!22] (\\x,\\y) rectangle (\\x+1,\\y+1); \\draw[line width=0.9pt] (\\x,\\y) rectangle (\\x+1,\\y+1);}\n'
        '\\node at (0.5,-0.55) {Hình $(3)$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho ba hình phẳng $(1)$, $(2)$, $(3)$ được ghép từ các ô vuông nhỏ bằng nhau có cạnh bằng $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình nào có tâm đối xứng? Hình nào có trục đối xứng? Hãy chỉ rõ vị trí tâm đối xứng (nếu có) và số trục đối xứng của mỗi hình.\n'
        '\\item Tính diện tích và chu vi đường viền ngoài của cả ba hình trên rồi lập bảng tổng hợp kết quả.\n'
        '\\end{enumEX}'
        % (k, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét tính đối xứng của từng hình:\\\\\n'
        '- Hình $(1)$ (dạng chữ Z): \\textbf{có tâm đối xứng} là trung điểm của đoạn nối chung giữa hai ô vuông ở giữa; không có trục đối xứng nào (khi gấp theo bất kì đường thẳng nào cũng không chồng khít lên nhau).\\\\\n'
        '- Hình $(2)$ (dạng chữ T): \\textbf{không có tâm đối xứng} vì khi quay $180^\\circ$ chữ T bị lộn ngược; có đúng $1$ trục đối xứng thẳng đứng đi qua chính giữa hai ô nằm dọc.\\\\\n'
        '- Hình $(3)$ (dạng dấu cộng $+$): \\textbf{có tâm đối xứng} là tâm của ô vuông chính giữa; đồng thời có $4$ trục đối xứng (đường thẳng đứng, đường nằm ngang và hai đường chéo qua tâm ô chính giữa).\n'
        '\\item Diện tích mỗi ô vuông nhỏ là $%s^2 = %s\\text{ cm}^2$. Đếm số đoạn cạnh ô vuông ở viền ngoài của từng hình ta có chu vi và diện tích như sau:\\\\\n'
        '- Hình $(1)$ gồm $4$ ô vuông và viền ngoài dài $10$ cạnh ô vuông: $S_1 = 4 \\cdot %s = %s\\text{ cm}^2$, $C_1 = 10 \\cdot %s = %s\\text{ cm}$.\\\\\n'
        '- Hình $(2)$ gồm $4$ ô vuông và viền ngoài dài $10$ cạnh ô vuông: $S_2 = 4 \\cdot %s = %s\\text{ cm}^2$, $C_2 = 10 \\cdot %s = %s\\text{ cm}$.\\\\\n'
        '- Hình $(3)$ gồm $5$ ô vuông và viền ngoài dài $12$ cạnh ô vuông: $S_3 = 5 \\cdot %s = %s\\text{ cm}^2$, $C_3 = 12 \\cdot %s = %s\\text{ cm}$.\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Hình} & \\textbf{Tâm đối xứng} & \\textbf{Số trục đối xứng} & \\textbf{Chu vi (cm)} & \\textbf{Diện tích (cm$^2$)} \\\\\n'
        '\\hline\n'
        '$(1)$ & Có & $0$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$(2)$ & Không & $1$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '$(3)$ & Có & $4$ & $%s$ & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\end{enumEX}'
        % (k, k * k, k * k, s1, k, p1, k * k, s1, k, p1, k * k, s3, k, p3, p1, s1, p1, s1, p3, s3)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
