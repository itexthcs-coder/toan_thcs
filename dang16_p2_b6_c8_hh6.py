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


def bt_dang16_p2_b6_c8_hh6(self):
    # Mat dong ho co dinh luc 2 gio hoac 5 gio (random 2 case co dinh)
    hr = random.choice([2, 5])
    deg = 30 * hr
    kind = 'góc nhọn' if deg < 90 else 'góc tù'
    wrong_kind = 'góc tù' if deg < 90 else 'góc nhọn'
    ang_hr = 90 - 30 * hr
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) circle (1.8);\n'
        '\\foreach \\k in {1,...,12} {\n'
        '  \\draw[line width=1pt] ({90-30*\\k}:1.65)--({90-30*\\k}:1.8);\n'
        '  \\node at ({90-30*\\k}:1.42) {$\\k$};\n'
        '}\n'
        '\\fill (0,0) circle (1pt);\n'
        '\\draw[line width=1pt, ->] (0,0)--(90:1.18);\n'
        '\\draw[line width=1pt, ->] (0,0)--(%d:0.85);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % ang_hr
    noidungcauhoi = ('Quan sát mặt đồng hồ treo tường khi đồng hồ chỉ đúng $%d$ giờ (như hình vẽ). Biết rằng $12$ vạch số chia mặt đồng hồ thành $12$ phần bằng nhau, mỗi khoảng giữa hai số liên tiếp ứng với góc $30^\\circ$.\\\\\n%s' % (hr, tikz))
    p1 = (
        ('\\True Lúc $%d$ giờ đúng, góc tạo bởi kim giờ và kim phút có số đo bằng $%d^\\circ$' % (hr, deg),
         'Đúng. Từ số $12$ đến số $%d$ có $%d$ khoảng, nên số đo góc giữa hai kim là $%d \\cdot 30^\\circ = %d^\\circ$.' % (hr, hr, hr, deg)),
        ('Lúc $%d$ giờ đúng, góc tạo bởi kim giờ và kim phút có số đo bằng $%d^\\circ$' % (hr, deg + 30),
         'Sai. Số đo góc lúc $%d$ giờ là $%d \\cdot 30^\\circ = %d^\\circ$.' % (hr, hr, deg)),
    )
    p2 = (
        ('\\True Góc tạo bởi hai kim lúc $%d$ giờ đúng là %s' % (hr, kind),
         'Đúng. Vì số đo góc bằng $%d^\\circ$ nên đây là %s.' % (deg, kind)),
        ('Góc tạo bởi hai kim lúc $%d$ giờ đúng là %s' % (hr, wrong_kind),
         'Sai. Góc có số đo $%d^\\circ$ phải là %s.' % (deg, kind)),
    )
    p3 = (
        ('\\True Khi đồng hồ chỉ $3$ giờ hoặc $9$ giờ đúng, hai kim tạo thành góc vuông ($90^\\circ$)',
         'Đúng. Khoảng cách giữa hai kim khi đó đúng $3$ khoảng giờ nên góc bằng $3 \\cdot 30^\\circ = 90^\\circ$ (góc vuông).'),
        ('Khi đồng hồ chỉ $12$ giờ đúng, hai kim tạo thành góc bẹt ($180^\\circ$)',
         'Sai. Lúc $12$ giờ đúng, hai kim trùng nhau nên tạo thành góc không ($0^\\circ$); lúc $6$ giờ đúng mới tạo thành góc bẹt ($180^\\circ$).'),
    )
    p4 = (
        ('\\True Trong các thời điểm giờ đúng, góc tạo bởi hai kim lúc $6$ giờ là góc bẹt ($180^\\circ$)',
         'Đúng. Lúc $6$ giờ đúng, kim giờ chỉ số $6$ và kim phút chỉ số $12$ tạo thành hai tia đối nhau nên cho góc bẹt $180^\\circ$.'),
        ('Lúc $4$ giờ đúng, góc tạo bởi hai kim nhỏ hơn góc vuông',
         'Sai. Lúc $4$ giờ đúng, góc giữa hai kim bằng $4 \\cdot 30^\\circ = 120^\\circ > 90^\\circ$ (góc tù).'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
