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


def bt_dang18_p4_b4_c8_hh6(self):
    # Real-world 3: O to chay tren quang duong AB (HD3 + H.8.37 SGK tr.55)
    v = random.choice([45, 50, 60])
    t_total = random.choice([2, 4])
    S = v * t_total
    half_S = S // 2
    t_half = t_total // 2
    t_2 = Decimal('1.5') if t_total == 2 else Decimal('2.5')
    s_2 = Decimal(str(v)) * t_2
    dist_M = s_2 - Decimal(str(half_S))
    dist_B = Decimal(str(S)) - s_2
    s_t2 = _fmt_dec(t_2)
    s_s2 = _fmt_dec(s_2)
    s_distM = _fmt_dec(dist_M)
    s_distB = _fmt_dec(dist_B)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (M) at (3,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (B) at (6,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (C) circle (1.2pt) node[above] {$C$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\node[below] at (3,-0.15) {$%d\\text{ km}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % S
    noidungcauhoi = (
        'Một chiếc xe ô tô chạy với vận tốc không đổi trên quãng đường thẳng $AB$ dài $%d\\text{ km}$ từ vị trí $A$ đến vị trí $B$ hết $%d$ giờ (hình vẽ). Trạm dừng nghỉ $M$ nằm tại trung điểm của quãng đường $AB$.\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính vận tốc của xe ô tô và cho biết sau khi đi được $%d$ giờ, xe cách vị trí $A$ và vị trí $B$ bao nhiêu ki-lô-mét.\n'
        '\\item Khi đi được $%s$ giờ từ $A$, xe đến vị trí $C$. Hãy tính khoảng cách từ điểm $C$ đến trạm dừng $M$ và đến điểm $B$, từ đó nhận xét $C$ có là trung điểm của đoạn thẳng $MB$ hay không.\n'
        '\\end{enumEX}'
    ) % (S, t_total, tikz, t_half, s_t2)
    if dist_M == dist_B:
        mid_cmt = 'Vì $C$ nằm giữa $M, B$ và $CM = CB = %s\\text{ km}$ nên $C$ chính là trung điểm của đoạn thẳng $MB$.' % s_distM
    else:
        mid_cmt = 'Vì $CM = %s\\text{ km} \\neq %s\\text{ km} = CB$ nên $C$ không phải là trung điểm của đoạn thẳng $MB$.' % (s_distM, s_distB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vận tốc không đổi của ô tô là: $\\dfrac{%d}{%d} = %d\\text{ (km/h)}$.\\\n'
        'Sau khi đi được $%d$ giờ, xe đi được quãng đường là: $%d \\cdot %d = %d\\text{ (km)}$.\\\n'
        'Vì $AM = \\dfrac{AB}{2} = \\dfrac{%d}{2} = %d\\text{ (km)}$ nên sau $%d$ giờ xe ở đúng trung điểm $M$, cách đều hai vị trí $A$ và $B$ một khoảng bằng $%d\\text{ km}$.\n'
        '\\item Sau $%s$ giờ, xe đi được quãng đường $AC = %d \\cdot %s = %s\\text{ (km)}$.\\\n'
        'Vì $%d < %s < %d$ nên điểm $C$ nằm giữa $M$ và $B$.\\\n'
        'Khoảng cách từ $C$ đến $M$ là: $CM = AC - AM = %s - %d = %s\\text{ (km)}$.\\\n'
        'Khoảng cách từ $C$ đến $B$ là: $CB = AB - AC = %d - %s = %s\\text{ (km)}$.\\\n'
        '%s\n'
        '\\end{enumEX}'
    ) % (S, t_total, v, t_half, v, t_half, half_S, S, half_S, t_half, half_S, s_t2, v, s_t2, s_s2, half_S, s_s2, S, s_s2, half_S, s_distM, S, s_s2, s_distB, mid_cmt)
    return _p4_wrap(noidungcauhoi, loigiai)
