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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang19_p3_b2_c8_hh6(self):
    k = random.choice([3, 4, 5])
    m = random.choice([1, 2, 3, 4])
    c_d = int(sp.binomial(k, 3))
    c_ray = int(sp.binomial(m + 2, 3))
    ans = c_d + k * c_ray
    kq_str = str(ans)
    if k == 3:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (2.8,2.4);\n'
            '\\coordinate (M1) at (1.0,0);\n'
            '\\coordinate (M2) at (2.8,0);\n'
            '\\coordinate (M3) at (4.6,0);\n'
            '\\draw[line width=1pt] (0,0)--(5.6,0);\n'
            '\\draw[line width=1pt] (O)--(M1);\n'
            '\\draw[line width=1pt] (O)--(M2);\n'
            '\\draw[line width=1pt] (O)--(M3);\n'
            '\\fill (O) circle (1pt) node[above] {$O$};\n'
            '\\fill (M1) circle (1pt) node[below] {$M_1$};\n'
            '\\fill (M2) circle (1pt) node[below] {$M_2$};\n'
            '\\fill (M3) circle (1pt) node[below] {$M_3$};\n'
            '\\node[right] at (5.6,0) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        m_names = '$M_1, M_2, M_3$'
    elif k == 4:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (3.0,2.4);\n'
            '\\coordinate (M1) at (0.9,0);\n'
            '\\coordinate (M2) at (2.3,0);\n'
            '\\coordinate (M3) at (3.7,0);\n'
            '\\coordinate (M4) at (5.1,0);\n'
            '\\draw[line width=1pt] (0,0)--(6.0,0);\n'
            '\\draw[line width=1pt] (O)--(M1);\n'
            '\\draw[line width=1pt] (O)--(M2);\n'
            '\\draw[line width=1pt] (O)--(M3);\n'
            '\\draw[line width=1pt] (O)--(M4);\n'
            '\\fill (O) circle (1pt) node[above] {$O$};\n'
            '\\fill (M1) circle (1pt) node[below] {$M_1$};\n'
            '\\fill (M2) circle (1pt) node[below] {$M_2$};\n'
            '\\fill (M3) circle (1pt) node[below] {$M_3$};\n'
            '\\fill (M4) circle (1pt) node[below] {$M_4$};\n'
            '\\node[right] at (6.0,0) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        m_names = '$M_1, M_2, M_3, M_4$'
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (3.2,2.4);\n'
            '\\coordinate (M1) at (0.8,0);\n'
            '\\coordinate (M2) at (2.0,0);\n'
            '\\coordinate (M3) at (3.2,0);\n'
            '\\coordinate (M4) at (4.4,0);\n'
            '\\coordinate (M5) at (5.6,0);\n'
            '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
            '\\draw[line width=1pt] (O)--(M1);\n'
            '\\draw[line width=1pt] (O)--(M2);\n'
            '\\draw[line width=1pt] (O)--(M3);\n'
            '\\draw[line width=1pt] (O)--(M4);\n'
            '\\draw[line width=1pt] (O)--(M5);\n'
            '\\fill (O) circle (1pt) node[above] {$O$};\n'
            '\\fill (M1) circle (1pt) node[below] {$M_1$};\n'
            '\\fill (M2) circle (1pt) node[below] {$M_2$};\n'
            '\\fill (M3) circle (1pt) node[below] {$M_3$};\n'
            '\\fill (M4) circle (1pt) node[below] {$M_4$};\n'
            '\\fill (M5) circle (1pt) node[below] {$M_5$};\n'
            '\\node[right] at (6.4,0) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        m_names = '$M_1, M_2, M_3, M_4, M_5$'
    noidungcauhoi = (
        'Tại một sân khấu, một đèn pha đặt tại vị trí $O$ rọi $%d$ tia sáng thẳng tới mép trước sân khấu (đường thẳng $d$) tại $%d$ vị trí đèn nền %s (như hình vẽ). '
        'Trên mỗi tia sáng từ $O$ đến $M_i$, người ta gắn thêm đúng $%d$ bóng đèn nhỏ nằm giữa $O$ và $M_i$ (không có ba bóng đèn nào khác thẳng hàng ngoài các bóng trên đường thẳng $d$ và trên từng tia sáng từ $O$). '
        'Hỏi trong toàn bộ các vị trí đèn (tính cả đèn pha $O$, $%d$ đèn nền trên $d$ và các bóng đèn nhỏ gắn thêm), có tất cả bao nhiêu bộ ba vị trí đèn thẳng hàng (không phân biệt thứ tự)?\\\\\n%s'
    ) % (k, k, m_names, m, k, tikz)
    loigiai = (
        '- Trên đường thẳng $d$ có $%d$ vị trí đèn nền nên số bộ ba vị trí đèn thẳng hàng trên $d$ là: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba).\\\\\n'
        '- Trên mỗi tia sáng $OM_i$ có $%d + 2 = %d$ vị trí đèn (gồm $O, M_i$ và $%d$ bóng đèn nhỏ nằm giữa), tạo thành $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba). Với $%d$ tia sáng có: $%d \\cdot %d = %d$ (bộ ba).\\\\\n'
        'Vậy tổng số bộ ba vị trí đèn thẳng hàng là: $%d + %d = %d$ (bộ ba).'
    ) % (k, k, k - 1, k - 2, c_d, m, m + 2, m, m + 2, m + 1, m, c_ray, k, k, c_ray, k * c_ray, c_d, k * c_ray, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
