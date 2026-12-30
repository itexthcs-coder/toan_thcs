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


def bt_dang20_p4_b4_c8_hh6(self):
    # Real-world 5: Hang rao / via he cong vien - dich chuyen ghe da de M la trung diem CD
    L = random.choice([16, 20, 24])
    half_L = L // 2
    a = random.choice([2, 3, 4])
    b = random.choice([1, 2, 3, 4, 5])
    while b == a:
        b = random.choice([1, 2, 3, 4, 5])
    mc = half_L - a
    md = half_L - b
    diff = abs(b - a)
    if b > a:
        move_dir = 'về phía đầu $B$ (ra xa điểm $M$)'
    else:
        move_dir = 'về phía điểm $M$ (cùng phía hướng về $A$)'
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (C) at (1.1,0);\n'
        '\\coordinate (M) at (3.0,0);\n'
        '\\coordinate (D) at (4.5,0);\n'
        '\\coordinate (B) at (6.0,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (C) circle (1.2pt) node[above] {$C$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (D) circle (1.2pt) node[above] {$D$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Trên một đoạn lối đi thẳng $AB$ trong công viên dài $%d\\text{ m}$ (như hình vẽ), người ta đặt một trụ đèn chính tại trung điểm $M$ của $AB$. Từ đầu $A$ đi vào $%d\\text{ m}$ người ta trồng một cây hoa $C$, còn từ đầu $B$ đi vào $%d\\text{ m}$ người ta đặt một ghế đá $D$.\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính khoảng cách $MC$ và $MD$, từ đó giải thích vì sao trụ đèn $M$ không phải là trung điểm của đoạn thẳng $CD$.\n'
        '\\item Muốn trụ đèn $M$ trở thành trung điểm của đoạn thẳng nối cây hoa $C$ và ghế đá (tức giữ nguyên $A, B, M, C$ và dời ghế đá $D$ đến vị trí mới $D\'$ trên đoạn $MB$), ta phải dịch chuyển ghế đá $D$ về phía nào và một khoảng bằng bao nhiêu mét?\n'
        '\\end{enumEX}'
    ) % (L, a, b, tikz)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $M$ là trung điểm của $AB$ nên $MA = MB = \\dfrac{%d}{2} = %d\\text{ (m)}$.\\\n'
        'Vì $C$ nằm giữa $A$ và $M$ nên $MC = MA - AC = %d - %d = %d\\text{ (m)}$.\\\n'
        'Vì $D$ nằm giữa $M$ và $B$ nên $MD = MB - BD = %d - %d = %d\\text{ (m)}$.\\\n'
        'Vì $MC = %d\\text{ m} \\neq %d\\text{ m} = MD$ nên $M$ không phải là trung điểm của đoạn thẳng $CD$.\n'
        '\\item Để $M$ là trung điểm của đoạn thẳng $CD\'$ (với $D\'$ thuộc đoạn $MB$) thì phải có $MD\' = MC = %d\\text{ m}$.\\\n'
        'Vì $MD = %d\\text{ m}$ nên cần dịch chuyển ghế đá $D$ %s một khoảng bằng $%d\\text{ m}$ (khi đó $BD\' = %d - %d = %d\\text{ m} = AC$).\n'
        '\\end{enumEX}'
    ) % (L, half_L, half_L, a, mc, half_L, b, md, mc, md, mc, md, move_dir, diff, half_L, mc, a)
    return _p4_wrap(noidungcauhoi, loigiai)
