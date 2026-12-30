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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang6_p4_b3_c8_hh6(self):
    pts = random.sample(['M', 'N', 'P', 'Q', 'A', 'B'], 4)
    pM, pN, pP, pQ = pts
    mn_10 = random.choice([55, 65, 72])
    mp_10 = random.choice([38, 42, 46])
    nq_10 = random.choice([45, 50, 52])
    mn_d = Decimal(str(mn_10)) / Decimal('10')
    mp_d = Decimal(str(mp_10)) / Decimal('10')
    nq_d = Decimal(str(nq_10)) / Decimal('10')
    np_mm = random.choice([30, 32, 34])
    np_d = Decimal(str(np_mm)) / Decimal('10')
    while np_mm in [mn_10, mp_10, nq_10]:
        np_mm += 1
        np_d = Decimal(str(np_mm)) / Decimal('10')
    pairs = [('%s%s' % (pM, pN), mn_10, _fmt_dec(mn_d)), ('%s%s' % (pM, pP), mp_10, _fmt_dec(mp_d)), ('%s%s' % (pN, pQ), nq_10, _fmt_dec(nq_d)), ('%s%s' % (pN, pP), np_mm, _fmt_dec(np_d))]
    pairs_sorted = sorted(pairs, key=lambda x: x[1])
    sorted_str = ' < '.join(['$%s$' % it[0] for it in pairs_sorted])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M) at (0.4,0.4);\n'
        '\\coordinate (N) at (5.0,0.4);\n'
        '\\coordinate (Q) at (2.0,2.5);\n'
        '\\coordinate (P) at (3.4,2.5);\n'
        '\\draw[line width=1pt] (M)--(P)--(N)--cycle;\n'
        '\\draw[line width=1pt] (M)--(Q)--(N);\n'
        '\\fill (M) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (N) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (Q) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (P) circle (1pt) node[above right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pQ, pP)
    noidungcauhoi = (
        'Quan sát hình vẽ dưới đây gồm hai tam giác chung cạnh $%s%s$ (bốn đỉnh $%s, %s, %s, %s$ không có ba điểm nào thẳng hàng):\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kể tên tất cả các đoạn thẳng được vẽ sẵn trên hình và cho biết nếu vẽ thêm tất cả các đoạn thẳng có hai đầu mút là hai trong bốn đỉnh trên thì cần vẽ thêm đoạn thẳng nào.\n'
        '\\item Biết $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$ và $%s%s = %d\\text{ mm}$. Hãy sắp xếp bốn đoạn thẳng $%s%s, %s%s, %s%s, %s%s$ theo thứ tự tăng dần của độ dài.\n'
        '\\end{enumEX}'
    ) % (pM, pN, pM, pN, pP, pQ, tikz, pM, pN, _fmt_dec(mn_d), pM, pP, _fmt_dec(mp_d), pN, pQ, _fmt_dec(nq_d), pN, pP, np_mm, pM, pN, pM, pP, pN, pQ, pN, pP)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Năm đoạn thẳng được vẽ sẵn trên hình gồm: $%s%s, %s%s, %s%s, %s%s$ và $%s%s$.\\\\\n'
        'Tổng số đoạn thẳng nối hai trong bốn điểm phân biệt là $\\dfrac{4 \\cdot 3}{2} = 6$ (đoạn thẳng), nên cần vẽ thêm duy nhất $1$ đoạn thẳng là $%s%s$.\n'
        '\\item Đổi $%s%s = %d\\text{ mm} = %s\\text{ cm}$.\\\\\n'
        'So sánh độ dài bốn đoạn thẳng: $%s\\text{ cm} < %s\\text{ cm} < %s\\text{ cm} < %s\\text{ cm}$.\\\\\n'
        'Vậy thứ tự tăng dần của độ dài là: %s.\n'
        '\\end{enumEX}'
    ) % (pM, pN, pM, pP, pP, pN, pM, pQ, pQ, pN, pP, pQ, pN, pP, np_mm, _fmt_dec(np_d), pairs_sorted[0][2], pairs_sorted[1][2], pairs_sorted[2][2], pairs_sorted[3][2], sorted_str)
    return _p4_wrap(noidungcauhoi, loigiai)
