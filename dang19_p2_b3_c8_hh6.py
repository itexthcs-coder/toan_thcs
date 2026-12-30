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
def bt_dang19_p2_b3_c8_hh6(self):
    h1_10 = random.choice([25, 28, 30, 32, 35])
    h2_10 = random.choice([15, 18, 20, 22])
    tot_10 = h1_10 + h2_10
    h1_dec = Decimal(str(h1_10)) / Decimal('10')
    h2_dec = Decimal(str(h2_10)) / Decimal('10')
    tot_dec = Decimal(str(tot_10)) / Decimal('10')
    tot_cm = tot_10 * 10
    diff_dec = h1_dec - h2_dec
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (G) at (1.5,0);\n'
        '\\coordinate (C) at (1.5,2.0);\n'
        '\\coordinate (D0) at (1.5,3.4);\n'
        '\\coordinate (D1) at (3.2,0);\n'
        '\\draw[line width=1pt] (0,0)--(4.4,0);\n'
        '\\draw[line width=1.4pt] (G)--(C);\n'
        '\\draw[line width=1.4pt] (C)--(D1);\n'
        '\\draw[line width=1pt, dashed] (C)--(D0);\n'
        '\\fill (G) circle (1.2pt) node[below] {$G$ (Gốc)};\n'
        '\\fill (C) circle (1.2pt) node[left] {$C$ (Chỗ gãy)};\n'
        '\\fill (D0) circle (1.2pt) node[above] {$D$ (Ngọn ban đầu)};\n'
        '\\fill (D1) circle (1.2pt) node[below right=1pt] {$D\'$ (Ngọn khi gãy)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một cái cây mọc thẳng đứng từ gốc $G$ đến ngọn $D$ bị bão làm gãy tại điểm $C$ (như hình vẽ minh họa). Người ta đo được phần thân đứng còn lại từ gốc $G$ đến chỗ gãy $C$ dài $GC = %s\\text{ m}$ và phần ngọn bị gãy $CD\'$ dài $%s\\text{ m}$ (chính bằng độ dài $CD$ ban đầu):\\\\\n%s' % (_fmt_dec(h1_dec), _fmt_dec(h2_dec), tikz))
    pair1 = (
        ('\\True Trước khi bị gãy, điểm $C$ nằm giữa hai điểm $G$ và $D$' % (),
         'Đúng. Trước khi gãy, cây mọc thẳng đứng từ $G$ qua $C$ tới $D$ nên $C$ nằm giữa $G$ và $D$.' % ()),
        ('Trước khi bị gãy, điểm $D$ nằm giữa hai điểm $G$ và $C$' % (),
         'Sai. $C$ là điểm gãy trên thân cây nên $C$ nằm giữa gốc $G$ và ngọn $D$.' % ()),
    )
    pair2 = (
        ('\\True Trước khi bị gãy, chiều cao $GD$ của cây bằng $%s\\text{ m}$' % _fmt_dec(tot_dec),
         'Đúng. Vì $C$ nằm giữa $G$ và $D$ nên $GD = GC + CD = %s + %s = %s\\text{ (m)}$.' % (_fmt_dec(h1_dec), _fmt_dec(h2_dec), _fmt_dec(tot_dec))),
        ('Trước khi bị gãy, chiều cao $GD$ của cây bằng $%s\\text{ m}$' % _fmt_dec(tot_dec + Decimal('0.5')),
         'Sai. Chiều cao ban đầu của cây là $GC + CD = %s + %s = %s\\text{ (m)}$.' % (_fmt_dec(h1_dec), _fmt_dec(h2_dec), _fmt_dec(tot_dec))),
    )
    pair3 = (
        ('\\True Đổi sang xăng-ti-mét, chiều cao ban đầu của cây là $%d\\text{ cm}$' % tot_cm,
         'Đúng. Vì $1\\text{ m} = 100\\text{ cm}$ nên $%s\\text{ m} = %d\\text{ cm}$.' % (_fmt_dec(tot_dec), tot_cm)),
        ('Phần ngọn bị gãy $CD$ dài hơn phần thân đứng $GC$' % (),
         'Sai. Vì $CD = %s\\text{ m} < %s\\text{ m} = GC$ nên phần ngọn ngắn hơn phần thân còn lại.' % (_fmt_dec(h2_dec), _fmt_dec(h1_dec))),
    )
    pair4 = (
        ('\\True Phần thân còn lại $GC$ dài hơn phần ngọn bị gãy $CD\'$ là $%s\\text{ m}$' % _fmt_dec(diff_dec),
         'Đúng. Hiệu độ dài giữa phần thân đứng và phần ngọn là: $GC - CD\' = %s - %s = %s\\text{ (m)}$.' % (_fmt_dec(h1_dec), _fmt_dec(h2_dec), _fmt_dec(diff_dec))),
        ('Khoảng cách từ $G$ đến vị trí ngọn $D\'$ sau khi gập xuống vẫn bằng đúng chiều cao ban đầu $%s\\text{ m}$' % _fmt_dec(tot_dec),
         'Sai. Vì ba điểm $G, C, D\'$ không thẳng hàng nên $GD\' < GC + CD\' = %s\\text{ m}$ (không bằng chiều cao ban đầu).' % _fmt_dec(tot_dec)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
