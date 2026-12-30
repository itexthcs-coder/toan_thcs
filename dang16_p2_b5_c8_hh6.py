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


def bt_dang16_p2_b5_c8_hh6(self):
    # Real-world 1: Dong ho (Van dung 2 + Bai 8.27 SGK tr.60)
    H = random.choice([7, 8])
    if H == 7:
        ticks_in = '4; 5; 6; 7'
        cnt_in = 4
        hr_ang = -127.5
        wrong_tick = '8'
    else:
        ticks_in = '4; 5; 6; 7; 8'
        cnt_in = 5
        hr_ang = -157.5
        wrong_tick = '9'
    # Draw clean TikZ analog clock face with numbers 1..12, minute hand at 3 (0 deg), hour hand at hr_ang
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.8);\n'
        '\\foreach \\k in {1,...,12} {\n'
        '  \\node at ({90-30*\\k}:1.45) {\\k};\n'
        '  \\draw[line width=1pt] ({90-30*\\k}:1.7)--({90-30*\\k}:1.8);\n'
        '}\n'
        '\\draw[line width=1pt, ->] (0,0)--(0:1.2);\n'
        '\\draw[line width=1pt, ->] (0,0)--(%s:0.85);\n'
        '\\fill (0,0) circle (1.8pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % str(hr_ang)
    noidungcauhoi = ('Quan sát mặt đồng hồ khi đồng hồ chỉ $%d$ giờ $15$ phút (như hình vẽ). Xét góc (không bẹt) tạo bởi kim giờ và kim phút tại thời điểm đó:\\\\\n%s' % (H, tikz))
    pair1 = (
        ('\\True Đỉnh của góc là tâm mặt đồng hồ và hai cạnh của góc là hai tia chứa kim giờ và kim phút' % (),
         'Đúng. Kim giờ và kim phút cùng xuất phát từ tâm mặt đồng hồ nên tạo thành một góc có đỉnh là tâm đồng hồ.' % ()),
        ('Kim giờ và kim phút tạo thành một góc bẹt lúc $%d$ giờ $15$ phút' % H,
         'Sai. Lúc $%d$ giờ $15$ phút, kim phút chỉ số $3$, kim giờ nằm giữa số $%d$ và $%d$ nên hai kim không đối nhau, không tạo thành góc bẹt.' % (H, H, H + 1)),
    )
    pair2 = (
        ('\\True Các vạch chỉ số nằm trong góc tạo bởi kim giờ và kim phút là: $%s$' % ticks_in,
         'Đúng. Lúc $%d$ giờ $15$ phút, kim phút ở vạch số $3$ và kim giờ đã vượt qua vạch số $%d$ (chưa tới vạch số $%d$) nên các vạch nằm bên trong góc là $%s$.' % (H, H, H + 1, ticks_in)),
        ('Vạch chỉ số $3$ cũng là một điểm trong của góc tạo bởi kim giờ và kim phút' % (),
         'Sai. Vạch số $3$ nằm ngay trên cạnh chứa kim phút nên không phải điểm trong của góc đó.' % ()),
    )
    pair3 = (
        ('\\True Có tất cả $%d$ vạch chỉ số trên mặt đồng hồ nằm trong góc tạo bởi kim giờ và kim phút lúc $%d$ giờ $15$ phút' % (cnt_in, H),
         'Đúng. Đếm các vạch $%s$ ta có đúng $%d$ vạch chỉ số nằm trong góc.' % (ticks_in, cnt_in)),
        ('Vạch chỉ số $%s$ nằm trong góc tạo bởi kim giờ và kim phút lúc $%d$ giờ $15$ phút' % (wrong_tick, H),
         'Sai. Vì kim giờ đang nằm giữa số $%d$ và số $%d$ nên vạch số $%s$ nằm ở bên ngoài góc.' % (H, H + 1, wrong_tick)),
    )
    pair4 = (
        ('\\True Khi đồng hồ chỉ đúng $6$ giờ, kim giờ và kim phút tạo thành một góc bẹt' % (),
         'Đúng. Lúc $6$ giờ đúng, kim phút chỉ thẳng số $12$ và kim giờ chỉ thẳng số $6$, là hai tia đối nhau nên tạo thành góc bẹt.' % ()),
        ('Lúc $3$ giờ $15$ phút, kim giờ và kim phút tạo thành một góc bẹt' % (),
         'Sai. Lúc $3$ giờ $15$ phút, hai kim gần trùng nhau (chỉ lệch nhau một chút), không tạo thành góc bẹt.' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
