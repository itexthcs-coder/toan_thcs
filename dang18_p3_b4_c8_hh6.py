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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang18_p3_b4_c8_hh6(self):
    # Real-world 3: Xe chay tren quang duong AB, cach trung diem M bao nhieu km / gio
    v = random.choice([40, 45, 50])
    half_S = random.choice([90, 100, 120])
    S = 2 * half_S
    t = random.choice([1, 3]) if v == 40 else (2 if v == 45 else random.choice([1, 2, 3]))
    # Ensure s_gone != half_S
    while v * t == half_S:
        t = 1
    s_gone = v * t
    dist = abs(half_S - s_gone)
    kq_str = str(dist)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (M) at (3,0);\n'
        '\\coordinate (B) at (6,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[left] {$A$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (B) circle (1.2pt) node[right] {$B$};\n'
        '\\node[below] at (3,-0.15) {$%d\\text{ km}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % S
    if s_gone < half_S:
        rel_str = 'Vì $%d\\text{ km} < %d\\text{ km}$ nên xe đang nằm giữa $A$ và $M$, cách trạm $M$ một khoảng: $%d - %d = %d\\text{ (km)}$.' % (s_gone, half_S, half_S, s_gone, dist)
    else:
        rel_str = 'Vì $%d\\text{ km} > %d\\text{ km}$ nên xe đã vượt qua trạm $M$, cách trạm $M$ một khoảng: $%d - %d = %d\\text{ (km)}$.' % (s_gone, half_S, s_gone, half_S, dist)
    noidungcauhoi = ('Một chiếc ô tô xuất phát từ $A$ đi thẳng về phía $B$ trên quãng đường $AB$ dài $%d\\text{ km}$ với vận tốc không đổi $%d\\text{ km/h}$ (hình vẽ). Trạm dừng nghỉ $M$ nằm tại trung điểm của quãng đường $AB$.\\\n%sSau khi xe chạy được $%d$ giờ, vị trí của xe còn cách trạm dừng nghỉ $M$ bao nhiêu ki-lô-mét?' % (S, v, tikz, t))
    loigiai = ('Vì $M$ là trung điểm của quãng đường $AB$ nên $AM = \\dfrac{%d}{2} = %d\\text{ (km)}$.\\\nQuãng đường ô tô đi được sau $%d$ giờ là: $%d \\cdot %d = %d\\text{ (km)}$.\\\n%s' % (S, half_S, t, v, t, s_gone, rel_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
