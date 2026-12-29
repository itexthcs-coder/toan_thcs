import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang16_p2_b1_c8_hh6(self):
    d1 = random.choice([20, 25, 30, 35])
    d2 = random.choice([25, 30, 40, 45])
    d3 = random.choice([15, 20, 25])
    total_d = d1 + d2
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P'], 4)
    pA, pB, pC, pD = pts[0], pts[1], pts[2], pts[3]
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0.8,0.2) rectangle (1.1,2.6);\n'
        '\\draw[line width=1pt] (2.8,0.2) rectangle (3.1,2.6);\n'
        '\\draw[line width=1pt] (4.8,0.2) rectangle (5.1,2.6);\n'
        '\\coordinate (A) at (0.95,1.4);\n'
        '\\coordinate (B) at (2.95,1.4);\n'
        '\\coordinate (C) at (4.95,1.4);\n'
        '\\coordinate (D) at (2.95,2.1);\n'
        '\\draw[line width=1pt, dashed] (0.1,1.4)--(6.0,1.4);\n'
        '\\fill (A) circle (1.2pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[below right] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1.2pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = ('Trong thí nghiệm kiểm tra sự truyền thẳng của ánh sáng (hình vẽ), đặt ba tấm bìa có đục các lỗ nhỏ $%s, %s, %s$ (lần lượt trên tấm bìa thứ nhất, thứ hai và thứ ba) sao cho mắt đặt ở phía trước lỗ $%s$ nhìn thấy ngọn nến qua lỗ $%s$ (tấm bìa thứ nhất cách tấm bìa thứ hai $%d\\text{ cm}$, tấm bìa thứ hai cách tấm bìa thứ ba $%d\\text{ cm}$, ngọn nến đặt sau tấm bìa thứ ba $%d\\text{ cm}$ trên cùng tia sáng). Trên tấm bìa thứ hai còn có một lỗ nhỏ $%s$ nằm lệch phía trên lỗ $%s$.\\\\\n%s' % (pA, pB, pC, pA, pC, d1, d2, d3, pD, pB, tikz))
    pair1 = (
        ('\\True Vì ánh sáng truyền theo đường thẳng nên ba lỗ nhỏ $%s, %s, %s$ thẳng hàng' % (pA, pB, pC),
         'Đúng. Mắt nhìn thấy ngọn nến qua cả ba lỗ $%s, %s, %s$ chứng tỏ tia sáng đi thẳng qua cả ba lỗ, tức là $%s, %s, %s$ cùng nằm trên một đường thẳng.' % (pA, pB, pC, pA, pB, pC)),
        ('Để ánh sáng truyền từ ngọn nến tới mắt qua ba lỗ nhỏ thì $%s, %s, %s$ không cần thẳng hàng' % (pA, pB, pC),
         'Sai. Trong môi trường đồng tính, ánh sáng truyền đi theo đường thẳng nên $%s, %s, %s$ bắt buộc phải thẳng hàng.' % (pA, pB, pC)),
    )
    pair2 = (
        ('\\True Ba điểm $%s, %s, %s$ không thẳng hàng nên mắt đặt ở $%s$ không thể nhìn thấy ánh sáng truyền qua lỗ $%s$ đến $%s$' % (pA, pD, pC, pA, pD, pC),
         'Đúng. Lỗ $%s$ nằm lệch lên trên không thuộc đường thẳng $%s%s$, nên $%s, %s, %s$ không thẳng hàng và tia sáng đi từ $%s$ qua $%s$ không thể đi tới $%s$.' % (pD, pA, pC, pA, pD, pC, pC, pD, pA)),
        ('Đường thẳng $%s%s$ trùng với đường thẳng $%s%s$' % (pA, pD, pA, pC),
         'Sai. Vì $%s$ không nằm trên đường thẳng $%s%s$ nên đường thẳng $%s%s$ và $%s%s$ là hai đường thẳng cắt nhau tại $%s$.' % (pD, pA, pC, pA, pD, pA, pC, pA)),
    )
    pair3 = (
        ('\\True Khi ba lỗ thẳng hàng theo thứ tự $%s, %s, %s$ như trên hình, khoảng cách từ lỗ $%s$ đến lỗ $%s$ theo phương đường thẳng truyền sáng là $%d\\text{ cm}$' % (pA, pB, pC, pA, pC, total_d),
         'Đúng. Vì $%s, %s, %s$ thẳng hàng và $%s$ nằm giữa $%s, %s$ nên khoảng cách từ $%s$ đến $%s$ là $%d + %d = %d\\text{ cm}$.' % (pA, pB, pC, pB, pA, pC, pA, pC, d1, d2, total_d)),
        ('Khoảng cách từ lỗ $%s$ đến ngọn nến dọc theo tia sáng là $%d\\text{ cm}$' % (pA, total_d),
         'Sai. Khoảng cách từ lỗ $%s$ đến ngọn nến dọc theo tia sáng là $%d + %d + %d = %d\\text{ cm}$.' % (pA, d1, d2, d3, total_d + d3)),
    )
    pair4 = (
        ('\\True Đường thẳng $%s%s$ và đường thẳng $%s%s$ cắt nhau tại $%s$' % (pA, pD, pC, pD, pD),
         'Đúng. Vì $%s, %s, %s$ không thẳng hàng nên hai đường thẳng $%s%s$ và $%s%s$ phân biệt và cắt nhau tại $%s$.' % (pA, pC, pD, pA, pD, pC, pD, pD)),
        ('Nếu dịch nhẹ tấm bìa thứ hai theo phương ngang sang trái hoặc phải nhưng giữ nguyên độ cao của lỗ $%s$ thì đường thẳng $%s%s$ song song với đường thẳng $%s%s$' % (pD, pB, pD, pA, pC),
         'Sai. Hai đường thẳng $%s%s$ và $%s%s$ luôn cắt nhau tại $%s$, không thể song song.' % (pB, pD, pA, pC, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
