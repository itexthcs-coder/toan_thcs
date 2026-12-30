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


def bt_dang19_p2_b4_c8_hh6(self):
    # Real-world 4: Vong quay mat troi (Van dung SGK tr.56)
    h_min = random.choice([4, 6, 8, 10])
    R = random.choice([25, 27, 30, 35])
    diam = 2 * R
    h_max = h_min + diam
    h_axis = h_min + R
    h_cabin_top_mid = (h_max + h_axis)
    # Use integer check: (h_max + h_axis)/2 might end in .5
    h_top_quarter = Decimal(str(h_max + h_axis)) / Decimal('2')
    s_top_q = _fmt_dec(h_top_quarter)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.6) circle (1.2);\n'
        '\\fill (0,1.6) circle (1.4pt) node[right=2pt] {$O$};\n'
        '\\fill (0,2.8) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (0,0.4) circle (1.2pt) node[above right=1pt] {$B$};\n'
        '\\draw[line width=1pt] (-1.4,0)--(1.6,0);\n'
        '\\draw[line width=1pt, dashed] (0,2.8)--(0,0);\n'
        '\\draw[line width=1pt] (-0.5,0)--(0,1.6)--(0.5,0);\n'
        '\\node[below] at (0,-0.05) {Mặt đất};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một vòng quay mặt trời trong khu vui chơi (như hình vẽ) có điểm cao nhất $A$ ở độ cao $%d\\text{ m}$ và điểm thấp nhất $B$ ở độ cao $%d\\text{ m}$ so với mặt đất. Biết trục quay $O$ là trung điểm của đoạn thẳng thẳng đứng $AB$.\\\n%s' % (h_max, h_min, tikz))
    pair1 = (
        ('\\True Đường kính của vòng quay bằng $%d\\text{ m}$ và độ dài $OA = OB = %d\\text{ m}$' % (diam, R),
         'Đúng. Đường kính vòng quay là $AB = %d - %d = %d\\text{ m}$. Vì trục $O$ là trung điểm của $AB$ nên $OA = OB = \\dfrac{%d}{2} = %d\\text{ (m)}$.' % (h_max, h_min, diam, diam, R)),
        ('Đường kính của vòng quay bằng $%d\\text{ m}$' % (h_max + h_min),
         'Sai. Đường kính là khoảng cách giữa điểm cao nhất và thấp nhất: $AB = %d - %d = %d\\text{ m}$.' % (h_max, h_min, diam)),
    )
    pair2 = (
        ('\\True Trục quay $O$ nằm ở độ cao $%d\\text{ m}$ so với mặt đất' % h_axis,
         'Đúng. Độ cao của trục $O$ so với mặt đất là $%d + OB = %d + %d = %d\\text{ (m)}$ (hoặc $\\dfrac{%d + %d}{2} = %d\\text{ m}$).' % (h_min, h_min, R, h_axis, h_max, h_min, h_axis)),
        ('Trục quay $O$ nằm ở độ cao $%d\\text{ m}$ so với mặt đất' % (diam // 2),
         'Sai. Điểm thấp nhất $B$ đã cách mặt đất $%d\\text{ m}$ nên trục $O$ cách mặt đất $%d + %d = %d\\text{ (m)}$.' % (h_min, h_min, R, h_axis)),
    )
    pair3 = (
        ('\\True Độ cao của một ca-bin nằm ở đúng trung điểm đoạn $OA$ (trên đoạn thẳng đứng $AB$) là $%s\\text{ m}$' % s_top_q,
         'Đúng. Trung điểm của $OA$ cách $O$ một khoảng $\\dfrac{%d}{2}$ nên ở độ cao $\\dfrac{%d + %d}{2} = %s\\text{ (m)}$.' % (R, h_max, h_axis, s_top_q)),
        ('Hiệu độ cao giữa trục quay $O$ và điểm thấp nhất $B$ lớn hơn hiệu độ cao giữa điểm cao nhất $A$ và trục quay $O$' % (),
         'Sai. Vì $O$ là trung điểm $AB$ nên khoảng cách theo phương thẳng đứng từ $O$ đến $A$ và từ $O$ đến $B$ đều bằng bán kính $%d\\text{ m}$.' % R),
    )
    pair4 = (
        ('\\True Nếu hai ca-bin đang ở hai vị trí cao nhất $A$ và thấp nhất $B$ thì hiệu độ cao giữa chúng luôn gấp đôi khoảng cách từ trục $O$ đến một trong hai ca-bin đó' % (),
         'Đúng. Hiệu độ cao giữa $A$ và $B$ là độ dài đường kính $AB$, gấp đôi bán kính $OA = OB = %d\\text{ m}$.' % R),
        ('Nếu nâng toàn bộ chân đế thêm $2\\text{ m}$ thì bán kính của vòng quay cũng tăng thêm $2\\text{ m}$' % (),
         'Sai. Nâng chân đế chỉ làm độ cao các điểm $A, B$ và trục $O$ so với mặt đất cùng tăng thêm $2\\text{ m}$, còn bán kính $OA = %d\\text{ m}$ không đổi.' % R),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
