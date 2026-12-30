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


def bt_dang17_p2_b6_c8_hh6(self):
    ang = random.choice([65, 70, 75, 80, 85])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (O) at (1.5,0);\n'
        '\\coordinate (X) at (2.8,0);\n'
        '\\coordinate (T) at (0,3.2);\n'
        '\\coordinate (Y) at (0.85,2.4);\n'
        '\\draw[line width=1pt] (H)--(X);\n'
        '\\draw[line width=1pt] (H)--(T);\n'
        '\\draw[line width=1pt] (0,0.28)--(0.28,0.28)--(0.28,0);\n'
        '\\draw[line width=1pt] (O)--(Y);\n'
        '\\draw[line width=1pt] (1.15,0) arc (180:105:0.35);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (H) circle (1pt) node[below left] {$H$};\n'
        '\\node[right] at (X) {$x$};\n'
        '\\node[above right] at (Y) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một chiếc thang đặt dựa vào bức tường thẳng đứng vuông góc với mặt đất tại $H$, chân thang đặt tại $O$ (như hình vẽ). Gọi góc nghiêng giữa thang và mặt đất về phía tường là $\\widehat{HOy} = %d^\\circ$, và tia $Ox$ nằm trên mặt đất hướng ra xa tường. Biết góc đặt thang đảm bảo an toàn vào khoảng $75^\\circ$.\\\\\n%s' % (ang, tikz))
    ang_xoy = 180 - ang
    p1 = (
        ('\\True Góc nghiêng $\\widehat{HOy}$ giữa thang và mặt đất phía chân tường là góc nhọn',
         'Đúng. Vì $\\widehat{HOy} = %d^\\circ < 90^\\circ$ nên là góc nhọn.' % ang),
        ('Góc nghiêng $\\widehat{HOy}$ là góc tù',
         'Sai. $\\widehat{HOy} = %d^\\circ < 90^\\circ$ là góc nhọn.' % ang),
    )
    p2 = (
        ('\\True Góc tạo bởi thang với tia $Ox$ hướng ra ngoài là $\\widehat{xOy} = %d^\\circ$ (góc tù)' % ang_xoy,
         'Đúng. Vì $OH$ và $Ox$ là hai tia đối nhau nên $\\widehat{xOy} = 180^\\circ - %d^\\circ = %d^\\circ$, là góc tù.' % (ang, ang_xoy)),
        ('Góc $\\widehat{xOy}$ là góc nhọn có số đo nhỏ hơn $90^\\circ$' % (),
         'Sai. $\\widehat{xOy} = 180^\\circ - %d^\\circ = %d^\\circ > 90^\\circ$ là góc tù.' % (ang, ang_xoy)),
    )
    if ang == 75:
        p3_t = ('Chiếc thang được đặt đúng chuẩn góc an toàn ($75^\\circ$)',
                'Đúng. $\\widehat{HOy} = 75^\\circ$ đúng bằng góc an toàn.')
        p3_f = ('Góc đặt thang lệch so với góc an toàn $75^\\circ$ một lượng $15^\\circ$',
                'Sai. Góc đặt thang bằng đúng $75^\\circ$.')
    else:
        rel_75 = ('nhỏ hơn' if ang < 75 else 'lớn hơn')
        w_rel = ('bằng đúng' if ang != 75 else 'lớn hơn')
        p3_t = ('Góc nghiêng $\\widehat{HOy}$ %s mức chuẩn an toàn $75^\\circ$ đúng $%d^\\circ$' % (rel_75, abs(ang - 75)),
                'Đúng. Chênh lệch với $75^\\circ$ là $|%d^\\circ - 75^\\circ| = %d^\\circ$.' % (ang, abs(ang - 75)))
        p3_f = ('Góc nghiêng $\\widehat{HOy}$ %s mức chuẩn an toàn $75^\\circ$' % w_rel,
                'Sai. Vì $\\widehat{HOy} = %d^\\circ \\neq 75^\\circ$.' % ang)
    p3 = (('\\True ' + p3_t[0], p3_t[1]), p3_f)
    p4 = (
        ('\\True Góc giữa mặt tường thẳng đứng và mặt đất tại $H$ là góc vuông ($90^\\circ$)',
         'Đúng. Bức tường thẳng đứng vuông góc với mặt đất nên góc tại $H$ bằng $90^\\circ$.'),
        ('Nếu dựng thang thẳng đứng sát vào tường thì góc nghiêng với mặt đất là góc bẹt',
         'Sai. Nếu dựng thang thẳng đứng thì thang vuông góc mặt đất, tạo góc $90^\\circ$ (góc vuông), không phải góc bẹt.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
