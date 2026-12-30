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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')
def bt_dang20_p2_b3_c8_hh6(self):
    ab = random.choice([250, 300, 350, 400])
    bc = random.choice([150, 200, 250])
    cd = random.choice([300, 350, 450])
    ac = ab + bc
    bd = bc + cd
    ad = ab + bc + cd
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.4,0);\n'
        '\\coordinate (B) at (2.4,0);\n'
        '\\coordinate (C) at (4.4,0);\n'
        '\\coordinate (D) at (6.4,0);\n'
        '\\draw[line width=1.2pt] (A)--(D);\n'
        '\\fill (A) circle (1.2pt) node[below] {$A$ (Cổng)};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$ (Trạm 1)};\n'
        '\\fill (C) circle (1.2pt) node[below] {$C$ (Trạm 2)};\n'
        '\\fill (D) circle (1.2pt) node[above] {$D$ (Hồ nước)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Trên một con đường thẳng trong công viên, từ cổng $A$ đến hồ nước $D$ có hai trạm nghỉ $B$ và $C$ nằm theo thứ tự $A, B, C, D$ (như hình vẽ). Biết khoảng cách $AB = %d\\text{ m}$, $AC = %d\\text{ m}$ và $BD = %d\\text{ m}$:\\\\\n%s' % (ab, ac, bd, tikz))
    pair1 = (
        ('\\True Khoảng cách giữa hai trạm nghỉ $B$ và $C$ là $%d\\text{ m}$' % bc,
         'Đúng. Vì trạm $B$ nằm giữa $A$ và $C$ nên $BC = AC - AB = %d - %d = %d\\text{ (m)}$.' % (ac, ab, bc)),
        ('Khoảng cách giữa hai trạm nghỉ $B$ và $C$ là $%d\\text{ m}$' % (ac + ab),
         'Sai. $B$ nằm giữa $A$ và $C$ nên phải lấy $AC - AB = %d - %d = %d\\text{ (m)}$.' % (ac, ab, bc)),
    )
    pair2 = (
        ('\\True Khoảng cách từ trạm $C$ đến hồ nước $D$ là $%d\\text{ m}$' % cd,
         'Đúng. Vì $C$ nằm giữa $B$ và $D$ nên $CD = BD - BC = %d - %d = %d\\text{ (m)}$.' % (bd, bc, cd)),
        ('Khoảng cách từ trạm $C$ đến hồ nước $D$ là $%d\\text{ m}$' % (bd - ab if bd != ab + cd else bd + 50),
         'Sai. Ta có $CD = BD - BC = %d - %d = %d\\text{ (m)}$.' % (bd, bc, cd)),
    )
    pair3 = (
        ('\\True Tổng chiều dài con đường từ cổng $A$ đến hồ nước $D$ là $%d\\text{ m}$' % ad,
         'Đúng. Ta có $AD = AC + CD = %d + %d = %d\\text{ (m)}$ (hoặc $AB + BD = %d + %d = %d\\text{ m}$).' % (ac, cd, ad, ab, bd, ad)),
        ('Tổng chiều dài con đường từ cổng $A$ đến hồ nước $D$ là $%d\\text{ m}$' % (ac + bd),
         'Sai. Nếu cộng $AC + BD$ thì đoạn $BC$ bị tính hai lần; đúng phải là $AD = AC + BD - BC = %d + %d - %d = %d\\text{ (m)}$.' % (ac, bd, bc, ad)),
    )
    pair4 = (
        ('\\True Quãng đường $BD$ dài hơn quãng đường $AC$ là $%d\\text{ m}$' % (bd - ac) if bd > ac else ('\\True Hai quãng đường $AC$ và $BD$ có độ dài bằng nhau' if bd == ac else '\\True Quãng đường $AC$ dài hơn quãng đường $BD$ là $%d\\text{ m}$' % (ac - bd)),
         ('Đúng. So sánh $AC = %d\\text{ m}$ và $BD = %d\\text{ m}$ ta có $BD - AC = %d\\text{ m}$.' % (ac, bd, bd - ac)) if bd > ac else (('Đúng. Ta có $AC = %d\\text{ m} = BD$.' % ac) if bd == ac else ('Đúng. So sánh $AC = %d\\text{ m}$ và $BD = %d\\text{ m}$ ta có $AC - BD = %d\\text{ m}$.' % (ac, bd, ac - bd)))),
        ('Chặng đường $AB$ dài hơn chặng đường $CD$' if ab <= cd else 'Chặng đường $AB$ ngắn hơn chặng đường $CD$',
         'Sai. Ta có $AB = %d\\text{ m}$ và $CD = %d\\text{ m}$, nên $AB$ không thỏa mãn so sánh đó.' % (ab, cd)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
